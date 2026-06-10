from __future__ import annotations

import argparse
import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path


@dataclass
class SubtitleCue:
    index: int
    start_s: float
    end_s: float
    text: str
    position: str = "bottom"


@dataclass
class SubtitleOptions:
    max_chars: int = 58
    line_limit: int = 34
    min_duration_s: float = 1.05
    max_duration_s: float = 4.2
    font_size: int = 36
    position: str = "auto"
    margin_v: int = 46
    top_margin_v: int = 66
    side_margin: int = 210
    fade_ms: int = 100
    layout_sample_s: float = 2.0


@dataclass
class LayoutSample:
    time_s: float
    top_busy: float
    bottom_busy: float


@dataclass
class VoiceSegment:
    index: int
    start_s: float
    end_s: float
    text: str


def parse_timecode(value: str) -> float:
    parts = [int(part) for part in value.strip().split(":")]
    if len(parts) == 2:
        minutes, seconds = parts
        return minutes * 60 + seconds
    if len(parts) == 3:
        hours, minutes, seconds = parts
        return hours * 3600 + minutes * 60 + seconds
    raise ValueError(f"Unsupported timecode: {value}")


def clean_voice_text(text: str) -> str:
    text = re.sub(r"\[[^\]]+\]", " ", text)
    text = text.replace("`", "")
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def parse_voice_segments(script_path: Path) -> list[VoiceSegment]:
    heading_re = re.compile(r"^#{2,4}\s+(\d{1,2}:\d{2})(?:\s*-\s*|\s+--\s+)(\d{1,2}:\d{2})")
    segments: list[VoiceSegment] = []
    current_time: tuple[float, float] | None = None
    collecting = False
    buffer: list[str] = []

    def flush() -> None:
        nonlocal buffer, collecting, current_time
        if current_time is None or not buffer:
            buffer = []
            collecting = False
            return
        text = clean_voice_text("\n".join(buffer))
        if text:
            start_s, end_s = current_time
            segments.append(VoiceSegment(len(segments) + 1, start_s, end_s, text))
        buffer = []
        collecting = False

    for raw_line in script_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        heading = heading_re.match(line)
        if heading:
            flush()
            current_time = (parse_timecode(heading.group(1)), parse_timecode(heading.group(2)))
            continue

        if line == "**Voice-over**":
            flush()
            collecting = True
            continue

        if collecting and line.startswith("**") and line.endswith("**"):
            flush()
            continue

        if collecting and line.startswith("#"):
            flush()
            current_time = None
            continue

        if collecting and line:
            buffer.append(line)

    flush()

    if not segments:
        raise RuntimeError(f"No voice-over segments found in {script_path}")
    return segments


def ffmpeg_exe() -> str:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg was not found in PATH. Install ffmpeg or add it to PATH.")
    return ffmpeg


def probe_duration(path: Path) -> float:
    result = subprocess.run(
        [ffmpeg_exe(), "-i", str(path)],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    match = re.search(r"Duration:\s+(\d+):(\d+):(\d+(?:\.\d+)?)", result.stderr)
    if not match:
        raise RuntimeError(f"Could not read duration for {path}")
    hours = int(match.group(1))
    minutes = int(match.group(2))
    seconds = float(match.group(3))
    return hours * 3600 + minutes * 60 + seconds


def bright_pixel_ratio(frame: bytes, width: int, row_start: int, row_end: int) -> float:
    total = 0
    bright = 0
    stride = width * 3
    for row in range(row_start, row_end):
        offset = row * stride
        end = offset + stride
        for index in range(offset, end, 3):
            red = frame[index]
            green = frame[index + 1]
            blue = frame[index + 2]
            if red + green + blue > 170 or max(red, green, blue) - min(red, green, blue) > 48:
                bright += 1
            total += 1
    return bright / total if total else 0.0


def analyze_layout(video_path: Path, duration_s: float, sample_s: float) -> list[LayoutSample]:
    width = 320
    height = 180
    frame_size = width * height * 3
    command = [
        ffmpeg_exe(),
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        str(video_path),
        "-vf",
        f"fps=1/{sample_s},scale={width}:{height}",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "pipe:1",
    ]
    process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if process.stdout is None:
        raise RuntimeError("Could not read ffmpeg frame stream.")

    samples: list[LayoutSample] = []
    index = 0
    while True:
        frame = process.stdout.read(frame_size)
        if not frame:
            break
        if len(frame) != frame_size:
            break
        samples.append(
            LayoutSample(
                time_s=min(index * sample_s, duration_s),
                top_busy=bright_pixel_ratio(frame, width, 8, 48),
                bottom_busy=bright_pixel_ratio(frame, width, 134, 172),
            )
        )
        index += 1

    _, stderr = process.communicate()
    if process.returncode != 0:
        raise RuntimeError(stderr.decode("utf-8", errors="replace"))
    return samples


def choose_position(start_s: float, end_s: float, samples: list[LayoutSample], sample_s: float) -> str:
    if not samples:
        return "bottom"
    midpoint = (start_s + end_s) / 2
    index = max(0, min(len(samples) - 1, int(round(midpoint / sample_s))))
    sample = samples[index]
    if sample.bottom_busy > sample.top_busy * 1.25 and sample.bottom_busy > 0.035:
        return "top"
    return "bottom"


def srt_timestamp(seconds: float) -> str:
    millis_total = max(0, int(round(seconds * 1000)))
    hours = millis_total // 3_600_000
    minutes = (millis_total % 3_600_000) // 60_000
    secs = (millis_total % 60_000) // 1000
    millis = millis_total % 1000
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def ass_timestamp(seconds: float) -> str:
    centis_total = max(0, int(round(seconds * 100)))
    hours = centis_total // 360_000
    minutes = (centis_total % 360_000) // 6000
    secs = (centis_total % 6000) // 100
    centis = centis_total % 100
    return f"{hours:d}:{minutes:02d}:{secs:02d}.{centis:02d}"


def split_long_sentence(sentence: str, max_chars: int) -> list[str]:
    words = sentence.split()
    chunks: list[str] = []
    current: list[str] = []
    for word in words:
        candidate = " ".join([*current, word])
        if current and len(candidate) > max_chars:
            chunks.append(" ".join(current))
            current = [word]
        else:
            current.append(word)
    if current:
        chunks.append(" ".join(current))
    return chunks


def split_phrase(sentence: str, max_chars: int) -> list[str]:
    parts = [part.strip() for part in re.split(r"(?<=[,;:])\s+", sentence) if part.strip()]
    chunks: list[str] = []
    current = ""

    for part in parts:
        candidate = f"{current} {part}".strip()
        if current and len(candidate) > max_chars:
            chunks.extend(split_long_sentence(current, max_chars))
            current = part
        else:
            current = candidate

    if current:
        chunks.extend(split_long_sentence(current, max_chars))
    return chunks


def chunk_text(text: str, max_chars: int) -> list[str]:
    text = clean_voice_text(text)
    text = re.sub(r"\s+", " ", text)
    sentences = re.split(r"(?<=[.!?])\s+", text)
    chunks: list[str] = []

    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
        if len(sentence) <= max_chars:
            chunks.append(sentence)
        else:
            chunks.extend(split_phrase(sentence, max_chars))

    merged: list[str] = []
    for chunk in chunks:
        if merged and len(merged[-1]) + 1 + len(chunk) <= max_chars * 0.82:
            merged[-1] = f"{merged[-1]} {chunk}"
        else:
            merged.append(chunk)
    return merged


def wrap_subtitle(text: str, line_limit: int) -> str:
    words = text.split()
    lines: list[str] = []
    current: list[str] = []
    for word in words:
        candidate = " ".join([*current, word])
        if current and len(candidate) > line_limit:
            lines.append(" ".join(current))
            current = [word]
        else:
            current.append(word)
    if current:
        lines.append(" ".join(current))

    if len(lines) > 2:
        first: list[str] = []
        second: list[str] = []
        for word in words:
            target = first if len(" ".join(first)) <= len(" ".join(second)) else second
            target.append(word)
        lines = [" ".join(first), " ".join(second)]
    return "\n".join(lines[:2])


def distribute_durations(chunks: list[str], total_duration_s: float, options: SubtitleOptions) -> list[float]:
    weights = [max(8, len(chunk)) for chunk in chunks]
    total_weight = sum(weights)
    durations = [total_duration_s * weight / total_weight for weight in weights]

    if not durations:
        return []

    durations = [min(options.max_duration_s, max(options.min_duration_s, duration)) for duration in durations]
    factor = total_duration_s / sum(durations)
    return [duration * factor for duration in durations]


def build_cues(
    script_path: Path,
    video_duration_s: float,
    options: SubtitleOptions,
    layout_samples: list[LayoutSample] | None = None,
) -> list[SubtitleCue]:
    segments = parse_voice_segments(script_path)
    script_total_s = max(segment.end_s for segment in segments)
    scale = video_duration_s / script_total_s
    cues: list[SubtitleCue] = []

    for segment in segments:
        segment_start = segment.start_s * scale
        segment_end = segment.end_s * scale
        segment_duration = max(0.1, segment_end - segment_start)
        chunks = chunk_text(segment.text, options.max_chars)
        if not chunks:
            continue

        durations = distribute_durations(chunks, segment_duration, options)
        cursor = segment_start
        for chunk, duration in zip(chunks, durations):
            end = min(segment_end, cursor + duration)
            position = options.position
            if position == "auto":
                position = choose_position(cursor, end, layout_samples or [], options.layout_sample_s)
            cues.append(SubtitleCue(len(cues) + 1, cursor, end, wrap_subtitle(chunk, options.line_limit), position))
            cursor = end

    return cues


def write_srt(cues: list[SubtitleCue], path: Path) -> None:
    blocks: list[str] = []
    for cue in cues:
        blocks.append(
            f"{cue.index}\n"
            f"{srt_timestamp(cue.start_s)} --> {srt_timestamp(cue.end_s)}\n"
            f"{cue.text}\n"
        )
    path.write_text("\n".join(blocks), encoding="utf-8-sig")


def ass_escape(text: str) -> str:
    return text.replace("{", "(").replace("}", ")").replace("\n", r"\N")


def write_ass(cues: list[SubtitleCue], path: Path, options: SubtitleOptions) -> None:
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Bottom,Arial,{options.font_size},&H00FFFFFF,&H000000FF,&H00151515,&HAA000000,0,0,0,0,100,100,0,0,3,13,0,2,{options.side_margin},{options.side_margin},{options.margin_v},1
Style: Top,Arial,{options.font_size},&H00FFFFFF,&H000000FF,&H00151515,&HAA000000,0,0,0,0,100,100,0,0,3,13,0,8,{options.side_margin},{options.side_margin},{options.top_margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    prefix = rf"{{\fad({options.fade_ms},{options.fade_ms})\q2}}"
    events = [
        f"Dialogue: 0,{ass_timestamp(cue.start_s)},{ass_timestamp(cue.end_s)},{cue.position.title()},,0,0,0,,{prefix}{ass_escape(cue.text)}"
        for cue in cues
    ]
    path.write_text(header + "\n".join(events) + "\n", encoding="utf-8-sig")


def run_ffmpeg(args: list[str], cwd: Path | None = None) -> None:
    subprocess.run(
        [ffmpeg_exe(), "-hide_banner", "-y", *args],
        check=True,
        cwd=str(cwd) if cwd else None,
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Create subtitle files and subtitle videos for the dubbed Manim render.")
    parser.add_argument("--script", type=Path, default=root / "giai_doan_3_script_video" / "11_kich_ban_chi_tiet_50_60p.md")
    parser.add_argument("--video", type=Path, default=root / "dubbed_output" / "causality_for_llms_dubbed.mp4")
    parser.add_argument("--out-dir", type=Path, default=root / "dubbed_output")
    parser.add_argument("--max-chars", type=int, default=58, help="Maximum characters per subtitle cue.")
    parser.add_argument("--line-limit", type=int, default=34, help="Maximum characters per subtitle line.")
    parser.add_argument("--font-size", type=int, default=36)
    parser.add_argument("--position", choices=["auto", "bottom", "top"], default="auto")
    parser.add_argument("--margin-v", type=int, default=46, help="Vertical margin from the selected edge.")
    parser.add_argument("--top-margin-v", type=int, default=66, help="Vertical margin for auto/top subtitles.")
    parser.add_argument("--side-margin", type=int, default=210)
    parser.add_argument("--subtitle-only", action="store_true", help="Only write .srt/.ass files; skip video mux/render.")
    args = parser.parse_args()
    options = SubtitleOptions(
        max_chars=args.max_chars,
        line_limit=args.line_limit,
        font_size=args.font_size,
        position=args.position,
        margin_v=args.margin_v,
        top_margin_v=args.top_margin_v,
        side_margin=args.side_margin,
    )

    args.out_dir.mkdir(parents=True, exist_ok=True)
    srt_path = args.out_dir / "causality_for_llms_subtitles.srt"
    ass_path = args.out_dir / "causality_for_llms_subtitles.ass"
    softsub_video = args.out_dir / "causality_for_llms_dubbed_softsub.mp4"
    hardsub_video = args.out_dir / "causality_for_llms_dubbed_hardsub.mp4"

    video_duration = probe_duration(args.video)
    layout_samples = analyze_layout(args.video, video_duration, options.layout_sample_s) if options.position == "auto" else []
    cues = build_cues(args.script, video_duration, options, layout_samples)
    write_srt(cues, srt_path)
    write_ass(cues, ass_path, options)
    print(f"Wrote {len(cues)} cues")
    print(f"SRT: {srt_path}")
    print(f"ASS: {ass_path}")

    if args.subtitle_only:
        return

    run_ffmpeg(
        [
            "-i",
            str(args.video),
            "-i",
            str(srt_path),
            "-map",
            "0:v:0",
            "-map",
            "0:a:0",
            "-map",
            "1:0",
            "-c:v",
            "copy",
            "-c:a",
            "copy",
            "-c:s",
            "mov_text",
            "-metadata:s:s:0",
            "language=vie",
            str(softsub_video),
        ]
    )
    print(f"Soft-sub video: {softsub_video}")

    run_ffmpeg(
        [
            "-i",
            args.video.name,
            "-vf",
            f"ass={ass_path.name}",
            "-c:v",
            "libx264",
            "-preset",
            "veryfast",
            "-crf",
            "20",
            "-c:a",
            "copy",
            hardsub_video.name,
        ],
        cwd=args.out_dir,
    )
    print(f"Hard-sub video: {hardsub_video}")


if __name__ == "__main__":
    main()

from __future__ import annotations

import argparse
import asyncio
import csv
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

import edge_tts
import imageio_ffmpeg
from pydub import AudioSegment


VIDEO_NAMES = [
    "Act01_Intro_Reliability.mp4",
    "Act02_Causal_Graphs.mp4",
    "Act03_Intervention_Simpson.mp4",
    "Act04_Evaluating_LLMs.mp4",
    "Act05_Causally_Understanding_LLMs.mp4",
    "Act06_Mediation_Conclusion.mp4",
]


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


def format_time(seconds: float) -> str:
    total = max(0, int(round(seconds)))
    hours = total // 3600
    minutes = (total % 3600) // 60
    secs = total % 60
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def clean_voice_text(text: str) -> str:
    text = re.sub(r"\[[^\]]+\]", " ", text)
    text = text.replace("`", "")
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def safe_key(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("_")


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


def run_ffmpeg(args: list[str]) -> None:
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run([ffmpeg, "-hide_banner", "-loglevel", "error", "-y", *args], check=True)


def probe_duration(path: Path) -> float:
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    result = subprocess.run(
        [ffmpeg, "-i", str(path)],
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


def atempo_chain(speed: float) -> str:
    if speed <= 0:
        raise ValueError("Speed must be positive")
    filters: list[float] = []
    while speed > 2.0:
        filters.append(2.0)
        speed /= 2.0
    while speed < 0.5:
        filters.append(0.5)
        speed /= 0.5
    filters.append(speed)
    return ",".join(f"atempo={value:.6f}" for value in filters)


async def synthesize_segment(text: str, output: Path, voice: str, rate: str) -> None:
    communicate = edge_tts.Communicate(text=text, voice=voice, rate=rate)
    await communicate.save(str(output))


async def synthesize_missing(segments: list[VoiceSegment], segment_dir: Path, voice: str, rate: str) -> None:
    segment_dir.mkdir(parents=True, exist_ok=True)
    for segment in segments:
        output = segment_dir / f"seg_{segment.index:03d}.mp3"
        if output.exists() and output.stat().st_size > 0:
            continue
        print(f"TTS {segment.index:03d}: {format_time(segment.start_s)}-{format_time(segment.end_s)}")
        await synthesize_segment(segment.text, output, voice, rate)


def concatenate_videos(video_dir: Path, output_path: Path) -> None:
    list_path = output_path.with_suffix(".txt")
    lines = []
    for name in VIDEO_NAMES:
        path = video_dir / name
        if not path.exists():
            raise FileNotFoundError(path)
        lines.append(f"file '{path.as_posix()}'")
    list_path.write_text("\n".join(lines), encoding="utf-8")
    run_ffmpeg(["-f", "concat", "-safe", "0", "-i", str(list_path), "-c", "copy", str(output_path)])


def build_narration(
    segments: list[VoiceSegment],
    script_total_s: float,
    video_total_s: float,
    segment_dir: Path,
    adjusted_dir: Path,
    output_wav: Path,
    manifest_path: Path,
    fit_mode: str,
) -> None:
    adjusted_dir.mkdir(parents=True, exist_ok=True)
    decoded_dir = adjusted_dir.parent / "decoded_segments"
    decoded_dir.mkdir(parents=True, exist_ok=True)
    AudioSegment.converter = imageio_ffmpeg.get_ffmpeg_exe()
    scale = video_total_s / script_total_s
    full_audio = AudioSegment.silent(duration=int(video_total_s * 1000) + 500)

    with manifest_path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(
            [
                "index",
                "script_start",
                "script_end",
                "video_start",
                "video_end",
                "target_ms",
                "tts_ms",
                "raw_speed",
                "speed",
                "text_preview",
            ]
        )

        for segment in segments:
            input_mp3 = segment_dir / f"seg_{segment.index:03d}.mp3"
            decoded_wav = decoded_dir / f"seg_{segment.index:03d}.wav"
            adjusted_wav = adjusted_dir / f"seg_{segment.index:03d}.wav"
            start_ms = int(round(segment.start_s * scale * 1000))
            end_ms = int(round(segment.end_s * scale * 1000))
            target_ms = max(250, end_ms - start_ms)
            run_ffmpeg(["-i", str(input_mp3), "-ac", "2", "-ar", "44100", str(decoded_wav)])
            original = AudioSegment.from_wav(decoded_wav)
            tts_ms = len(original)
            raw_speed = tts_ms / target_ms
            speed = max(0.25, raw_speed)
            if fit_mode == "natural" and raw_speed <= 1.0:
                speed = 1.0

            run_ffmpeg(
                [
                    "-i",
                    str(decoded_wav),
                    "-filter:a",
                    atempo_chain(speed),
                    "-ac",
                    "2",
                    "-ar",
                    "44100",
                    str(adjusted_wav),
                ]
            )

            adjusted = AudioSegment.from_wav(adjusted_wav)
            if len(adjusted) < target_ms:
                adjusted += AudioSegment.silent(duration=target_ms - len(adjusted))
            adjusted = adjusted[:target_ms]
            full_audio = full_audio.overlay(adjusted, position=start_ms)

            writer.writerow(
                [
                    segment.index,
                    format_time(segment.start_s),
                    format_time(segment.end_s),
                    format_time(start_ms / 1000),
                    format_time(end_ms / 1000),
                    target_ms,
                    tts_ms,
                    f"{raw_speed:.3f}",
                    f"{speed:.3f}",
                    segment.text[:100],
                ]
            )

    full_audio = full_audio[: int(video_total_s * 1000)]
    full_audio.export(output_wav, format="wav")


def mux_audio(video_path: Path, audio_path: Path, output_path: Path) -> None:
    run_ffmpeg(
        [
            "-i",
            str(video_path),
            "-i",
            str(audio_path),
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-shortest",
            str(output_path),
        ]
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Generate Vietnamese narration and mux it into rendered Manim videos.")
    parser.add_argument("--script", type=Path, default=root / "giai_doan_3_script_video" / "11_kich_ban_chi_tiet_50_60p.md")
    parser.add_argument(
        "--video-dir",
        type=Path,
        default=root / "causal_llm_manim" / "media" / "videos" / "causality_for_llms_25min" / "1080p60",
    )
    parser.add_argument("--out-dir", type=Path, default=root / "dubbed_output")
    parser.add_argument("--voice", default="vi-VN-NamMinhNeural")
    parser.add_argument("--rate", default="-45%")
    parser.add_argument("--fit-mode", choices=["natural", "exact"], default="natural")
    parser.add_argument(
        "--force-concat",
        action="store_true",
        help="Rebuild the combined source video from --video-dir even if it already exists in --out-dir.",
    )
    args = parser.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    combined_video = args.out_dir / "causality_for_llms_combined_video.mp4"
    narration_wav = args.out_dir / "causality_for_llms_narration.wav"
    final_video = args.out_dir / "causality_for_llms_dubbed.mp4"
    manifest = args.out_dir / "dub_manifest.csv"
    segment_dir = args.out_dir / "tts_segments" / safe_key(f"{args.voice}_{args.rate}")
    adjusted_dir = args.out_dir / "adjusted_segments"

    segments = parse_voice_segments(args.script)
    script_total_s = max(segment.end_s for segment in segments)
    print(f"Parsed {len(segments)} voice segments, script total {format_time(script_total_s)}")

    asyncio.run(synthesize_missing(segments, segment_dir, args.voice, args.rate))

    if args.force_concat or not combined_video.exists():
        print("Concatenating rendered videos...")
        concatenate_videos(args.video_dir, combined_video)
    else:
        print(f"Using existing combined video: {combined_video}")

    video_total_s = probe_duration(combined_video)
    print(f"Video total {format_time(video_total_s)}")

    print("Building synced narration track...")
    build_narration(
        segments=segments,
        script_total_s=script_total_s,
        video_total_s=video_total_s,
        segment_dir=segment_dir,
        adjusted_dir=adjusted_dir,
        output_wav=narration_wav,
        manifest_path=manifest,
        fit_mode=args.fit_mode,
    )

    print("Muxing audio into video...")
    mux_audio(combined_video, narration_wav, final_video)
    print(f"Done: {final_video}")
    print(f"Manifest: {manifest}")


if __name__ == "__main__":
    main()

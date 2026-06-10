# Causality for LLMs - Dubbed Video

Du an nay tap trung vao ban video da long tieng Viet trong `dubbed_output`.
Thu muc da duoc don gon de giu lai output cuoi, script tao voice/subtitle, va source Manim can thiet neu muon render lai.

## Cau truc chinh

```text
dubbed_output/
  causality_for_llms_dubbed.mp4
  causality_for_llms_dubbed_softsub.mp4
  causality_for_llms_dubbed_hardsub.mp4
  causality_for_llms_subtitles.srt
  causality_for_llms_subtitles.ass
  causality_for_llms_narration.wav
  dub_manifest.csv
  tts_segments/
  adjusted_segments/
  decoded_segments/

causal_llm_manim/
  scenes/causality_for_llms_25min.py
  docs/
  subtitles/
  render_all.ps1
  render_all.sh

giai_doan_3_script_video/
  11_kich_ban_chi_tiet_50_60p.md

dub_video.py
subtitle_video.py
requirements.txt
linkyoutube.txt
```

## Cai dat

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Can co ffmpeg. Cac script dang dung `imageio-ffmpeg`, nen thuong se tu lay duoc binary ffmpeg cho phan xu ly video/audio.

## Tao lai voice-over va video dubbed

Mac dinh `dub_video.py` se dung lai file `dubbed_output/causality_for_llms_combined_video.mp4` neu file nay da ton tai.

```powershell
python dub_video.py
```

Neu da render lai 6 scene Manim va muon ghep lai source video tu dau:

```powershell
python dub_video.py --force-concat
```

## Tao lai subtitle

```powershell
python subtitle_video.py
```

Mac dinh script se tao subtitle kieu moi:

- chia loi thoai thanh cac cum ngan hon de xuat hien lan luot;
- hard-sub dung `.ass` voi fade nhe va nen ban trong suot;
- `--position auto` tu phan tich vung tren/duoi video de tranh de vao noi dung quan trong.

Mot vai tuy chon hay dung:

```powershell
# Chi tao lai .srt/.ass, khong render video
python subtitle_video.py --subtitle-only

# Ep tat ca subtitle xuong duoi hoac len tren
python subtitle_video.py --position bottom
python subtitle_video.py --position top

# Nho gon hon neu thay van hoi che noi dung
python subtitle_video.py --font-size 32 --max-chars 52 --line-limit 30
```

Script se tao lai:

- `dubbed_output/causality_for_llms_subtitles.srt`
- `dubbed_output/causality_for_llms_subtitles.ass`
- `dubbed_output/causality_for_llms_dubbed_softsub.mp4`
- `dubbed_output/causality_for_llms_dubbed_hardsub.mp4`

## Render lai Manim source

```powershell
cd causal_llm_manim
.\render_all.ps1
cd ..
python dub_video.py --force-concat
```

## Noi dung output nen nop/upload

Uu tien file `dubbed_output/causality_for_llms_dubbed_hardsub.mp4` neu can video co subtitle gan cung.
Dung `dubbed_output/causality_for_llms_dubbed_softsub.mp4` neu can subtitle mem.

#!/usr/bin/env python3
"""Transcribe videos and audio on your own Mac with Whisper. Nothing is uploaded anywhere.

Give it links (YouTube, Instagram, TikTok and most other public video pages) or files on your
computer. For each one it writes, into the output folder:
  <name>.txt   the plain transcript
  <name>.md    the transcript with a timestamp every paragraph
  <name>.srt   subtitles you can load into a video editor
  <name>.mp3   the audio (only with --keep-audio)

Run it through uv so you don't have to install Python packages yourself (Apple Silicon Mac):
  uv run --with mlx-whisper --with yt-dlp tools/transcribe.py <link or file> [more ...]
Options: --out <folder> (default: transcripts), --language en (default: detect),
         --keep-audio, --model <name> (default: mlx-community/whisper-large-v3-turbo-4bit)
Needs ffmpeg (brew install ffmpeg).
"""

from __future__ import annotations

import argparse
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DEFAULT_MODEL = "mlx-community/whisper-large-v3-turbo-4bit"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Transcribe videos and audio locally with Whisper.")
    parser.add_argument("sources", nargs="+", help="links or file paths")
    parser.add_argument("--out", default="transcripts", help="output folder (default: transcripts)")
    parser.add_argument("--language", default=None, help="language code such as en or es (default: detect)")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--keep-audio", action="store_true", help="also save the audio as an mp3")
    return parser.parse_args()


def safe_name(text: str) -> str:
    name = re.sub(r"[^A-Za-z0-9._ -]+", "", text).strip().replace(" ", "-")
    return name[:80] or "transcript"


def download(url: str, workdir: Path) -> tuple[Path, str]:
    """Download only the audio of a link with yt-dlp. Returns the file and a readable name."""
    import yt_dlp

    options = {
        "format": "bestaudio/best",
        "outtmpl": str(workdir / "%(id)s.%(ext)s"),
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,
        "noprogress": True,
    }
    with yt_dlp.YoutubeDL(options) as ydl:
        info = ydl.extract_info(url, download=True)
        path = Path(ydl.prepare_filename(info))
    title = info.get("title") or info.get("id") or "video"
    return path, safe_name(title)


def to_wav(source: Path, workdir: Path) -> Path:
    wav = workdir / (hashlib.sha1(str(source).encode()).hexdigest()[:12] + ".wav")
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(source), "-vn", "-ac", "1", "-ar", "16000", str(wav)],
        check=True,
    )
    return wav


def resolve_model(model: str) -> str:
    """Some MLX models name their weights model.safetensors; mlx-whisper wants weights.safetensors."""
    path = Path(model).expanduser()
    if not path.exists():
        from huggingface_hub import snapshot_download

        path = Path(snapshot_download(repo_id=model))
    path = path.resolve()
    if (path / "weights.safetensors").exists() or (path / "weights.npz").exists():
        return str(path)
    renamed = path / "model.safetensors"
    if not renamed.exists():
        raise FileNotFoundError(f"model {model!r} has no weights file")
    alias = Path(tempfile.gettempdir()) / "mlx-whisper-models" / hashlib.sha1(str(path).encode()).hexdigest()[:12]
    alias.mkdir(parents=True, exist_ok=True)
    for child in path.iterdir():
        link = alias / child.name
        if not link.exists():
            link.symlink_to(child)
    weights = alias / "weights.safetensors"
    if not weights.exists():
        weights.symlink_to(renamed)
    return str(alias)


def stamp(seconds: float, srt: bool = False) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}" if srt else f"{h:02}:{m:02}:{s:02}"


def write_outputs(result: dict, out: Path, name: str, source_label: str) -> list[Path]:
    segments = [s for s in result.get("segments", []) if s.get("text", "").strip()]
    text = " ".join(s["text"].strip() for s in segments)

    txt = out / f"{name}.txt"
    txt.write_text(text + "\n", encoding="utf-8")

    lines = [f"# {name}", "", f"Source: {source_label}", ""]
    paragraph: list[str] = []
    start = segments[0]["start"] if segments else 0.0
    for segment in segments:
        if not paragraph:
            start = segment["start"]
        paragraph.append(segment["text"].strip())
        if len(" ".join(paragraph)) > 600 or segment is segments[-1]:
            lines += [f"**[{stamp(start)}]** " + " ".join(paragraph), ""]
            paragraph = []
    md = out / f"{name}.md"
    md.write_text("\n".join(lines), encoding="utf-8")

    srt_lines = []
    for number, segment in enumerate(segments, start=1):
        srt_lines += [str(number), f"{stamp(segment['start'], True)} --> {stamp(segment['end'], True)}", segment["text"].strip(), ""]
    srt = out / f"{name}.srt"
    srt.write_text("\n".join(srt_lines), encoding="utf-8")
    return [txt, md, srt]


def main() -> int:
    args = parse_args()
    if not shutil.which("ffmpeg"):
        print("ffmpeg is missing. Install it with: brew install ffmpeg", file=sys.stderr)
        return 1
    import mlx_whisper

    out = Path(args.out).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    model = resolve_model(args.model)
    failures = 0

    with tempfile.TemporaryDirectory() as tmp:
        workdir = Path(tmp)
        for index, source in enumerate(args.sources, start=1):
            print(f"[{index}/{len(args.sources)}] {source}", flush=True)
            try:
                if re.match(r"^https?://", source):
                    media, name = download(source, workdir)
                else:
                    media = Path(source).expanduser()
                    if not media.exists():
                        raise FileNotFoundError(f"no such file: {media}")
                    name = safe_name(media.stem)
                wav = to_wav(media, workdir)
                result = mlx_whisper.transcribe(
                    str(wav),
                    path_or_hf_repo=model,
                    language=args.language,
                    verbose=None,
                    condition_on_previous_text=False,
                    compression_ratio_threshold=2.0,
                    logprob_threshold=-0.8,
                    no_speech_threshold=0.6,
                    hallucination_silence_threshold=1.5,
                    word_timestamps=True,
                )
                written = write_outputs(result, out, name, source)
                if args.keep_audio:
                    mp3 = out / f"{name}.mp3"
                    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(media), "-vn", "-b:a", "128k", str(mp3)], check=True)
                    written.append(mp3)
                if not result.get("segments"):
                    print("  no speech found", flush=True)
                for path in written:
                    print(f"  wrote {path}", flush=True)
            except Exception as error:  # one bad link must not stop the rest
                failures += 1
                print(f"  FAILED: {error}", flush=True)

    print(f"Done: {len(args.sources) - failures} of {len(args.sources)} transcribed into {out}/", flush=True)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

---
description: Turn videos or audio into text on this Mac with Whisper (links or files). Writes a transcript, a timestamped version and subtitles, and can save the audio. Usage: /transcribe <links or files> [what to do with the text]
---

# /transcribe: video and audio to text, on this computer

The tool is `tools/transcribe.py` in the second brain folder (if this folder has no `tools/`, use
the second brain path from `~/.claude/CLAUDE.md`). It runs Whisper locally; nothing is uploaded.

1. **Check the machine once.** It needs an Apple Silicon Mac (`uname -m` prints `arm64`), `uv` and
   `ffmpeg`. If either is missing, tell me and offer to install it:
   - uv: `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - ffmpeg: `brew install ffmpeg` (Homebrew first if needed, from https://brew.sh)

   On a Windows or Intel computer, say that this tool is Mac-only and offer to use
   `faster-whisper` with the `large-v3-turbo` model instead. Never use a small model; small models
   garble names and numbers.
2. **Run it** on every link and file I gave, from the folder I'm working in:

   ```
   uv run --with mlx-whisper --with yt-dlp <second brain>/tools/transcribe.py <links or files> --out transcripts
   ```
   Add `--keep-audio` when I ask for the audio, and `--language es` (or another code) when I say the
   language. The first run downloads the model (under 1 GB), so warn me it takes a few minutes.
   Public links work without a login. For a private or login-only video, ask me to download the
   file and give you the path.
3. **Read the transcript** (`transcripts/<name>.txt`) and do what I asked with it: a summary, the
   key points, quotes with timestamps from the `.md`, a blog post, captions, show notes. If I asked
   for nothing else, give me a five-line summary and where the files are.
4. Proper names and numbers are where Whisper slips. When one matters, say you are not sure and
   give the timestamp so I can check it.

Extra instructions from the user, if any: $ARGUMENTS

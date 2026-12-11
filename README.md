# Second Brain for Claude

A folder where Claude keeps notes on you, your business and your week, so every conversation picks
up where the last one ended. It works for any kind of business. You don't need to know how to code.

You use it with two commands:

- **`/hey-claude`** when you sit down to work. Claude reads its notes and tells you where things stand.
- **`/see-you-later`** when you're done. Claude saves what happened and leaves itself a note for next time.

There's one more for Sundays or Mondays: **`/plan-my-week`** picks the few things that matter most this week.

## What you need

- A paid Claude plan (Pro or higher) so you can use Claude Code.
- The Claude desktop app, from https://claude.ai/download

## Set it up (about 10 minutes)

1. **Download this folder.** On this page, click the green **Code** button, then **Download ZIP**.
   Open the ZIP. You'll get a folder called `building-system-for-dalton-main`.
2. **Put it somewhere you'll keep it.** Move the folder to your Desktop or Documents and rename it,
   for example `My Business Brain`. Don't move or rename it again after setup, or Claude will lose track of it.
3. **Open it in Claude.** Open the Claude desktop app, switch to **Code**, and choose that folder as
   the project. (If you like Terminal, you can also open the folder there and type `claude`.)
4. **Type `/hey-claude`.** The first time, Claude asks you a few questions about you and your
   business, one or two at a time, and writes your first notes.
5. **Optional but recommended:** say **"connect my second brain everywhere"**. Claude adds one line to
   its settings on your computer so it remembers you even when you open it in a different folder.

From then on, every work session starts with `/hey-claude` and ends with `/see-you-later`.

## The one habit that matters

**Always open Claude in this folder** (or do step 5). Claude's memory lives in the folder. If you open
Claude somewhere else without step 5, it won't know who you are.

## Building a whole product: `/big-build`

This kit also includes the process for building something big (an app, a subscription service,
a customer portal) with a team of Claude agents:

- **`/big-build <what to build>`** plans the pieces with you, checks every account and key first,
  gives each piece to its own builder agent, and ends with a plain hand-off note.
- **Four reviewer agents** check the work before it counts as done:
  - `review-tester` tries to break it and saves the proof.
  - `review-design` screenshots every screen on phone, tablet and desktop.
  - `review-customer` reads it as your buyer and says whether they would pay.
  - `review-simplify` cuts what nobody asked for.
- **`notes/build-brief-template.md`** has the ten questions to answer before a build. If you start
  `/big-build` without a brief, Claude asks them for you.

## Writing that doesn't sound like AI: `avoid-ai-writing`

A writing skill that finds and fixes the habits that make text sound machine-written (stock
phrases, padding, every sentence the same length). Say "run avoid-ai-writing on this" on an
email, a web page or a post. `/big-build` also runs it on every page and email a customer sees.
It's by Conor Bronsdon (github.com/conorbronsdon/avoid-ai-writing), MIT license, included as is.

## Videos to text: `/transcribe`

Type **`/transcribe`** with one or more links (YouTube, Instagram, TikTok and most public video
pages) or video and audio files on your computer. It runs Whisper on your own Mac, so nothing is
uploaded. You get a plain transcript, a version with timestamps, subtitles for a video editor, and
the audio as an mp3 if you ask. Then tell Claude what to do with it: summarize it, pull the best
quotes, turn it into a blog post or captions.

It needs an Apple Silicon Mac (M1 or newer). The first time, Claude offers to install two free
tools (uv and ffmpeg), and the first run downloads the speech model (under 1 GB).

To use the build kit, the writing skill and `/transcribe` in any folder, say **"install the build kit everywhere"** once in this
folder, then restart Claude. Big builds use a lot of Claude usage, so a Max plan is worth it.

## How to talk to it

Talk to it like an assistant who takes notes:

- "Remember that the Johnson order ships on the 15th."
- "From now on, keep emails short and skip the exclamation points."
- "What's waiting on me?"
- "Add a decision: do we raise prices in January?"

Claude never sends an email or a text, posts anything, spends money or deletes anything unless you
say so for that specific thing. Saying yes to a plan means Claude drafts it for you to check.

## What's inside

| Path | What it is |
|---|---|
| `CLAUDE.md` | The instructions Claude reads every session, including an "About me" section Claude fills in for you. |
| `memory/MEMORY.md` | The index of everything Claude remembers. One line per note, loaded every session. |
| `memory/*.md` | One file per note: you, how you like to work, each customer or project, this week's plan. |
| `memory/this-week.md` | The few things that matter this week, set by `/plan-my-week`. |
| `memory/decisions.md` | Decisions waiting on you, one row each. Claude adds to it and clears it. |
| `memory/next-session.md` | The note `/see-you-later` leaves for the next `/hey-claude`. |
| `memory/archive/` | Old notes, kept but not loaded every time. |
| `notes/` | Anything longer: checklists, scripts, call notes, price lists, how-tos. |
| `.claude/commands/` | The `/hey-claude`, `/see-you-later`, `/plan-my-week`, `/big-build` and `/transcribe` commands. |
| `tools/transcribe.py` | The video-to-text tool `/transcribe` runs. |
| `.claude/agents/` | The four reviewer agents `/big-build` uses. |
| `.claude/skills/avoid-ai-writing/` | The writing skill, with its MIT license. |
| `notes/build-brief-template.md` | The questions to answer before a big build. |

Every file is plain text. You can open and edit any of them yourself.

## Backing it up

The easiest backup is to keep the folder inside iCloud Drive, Google Drive, Dropbox or OneDrive.
If you use GitHub, put it in a **private** repository, because your notes are about your business.

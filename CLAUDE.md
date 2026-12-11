# CLAUDE.md: my second brain

This folder is my working memory with Claude. At the start of every session, read `memory/MEMORY.md`
(imported below) and follow it.

@memory/MEMORY.md

## About me
<!-- Claude fills this in on the first /hey-claude. Edit freely. -->
- Name:
- Business: (what it does, who it serves, where)
- Team: (just me, or who else works in it)
- Tools I use: (email, calendar, website, payments, customer list, anything else)
- What I want help with most:
- How I like Claude to talk: (short or detailed)

## How memory works here

- **One fact, one file** in `memory/`, with this header:

  ```
  ---
  name: short-slug
  description: one line, used to decide when this memory matters
  type: user | feedback | project | reference
  ---
  ```
  `user` = who I am. `feedback` = how I want Claude to work (always include a **Why:** line).
  `project` = ongoing work, with real dates. `reference` = where things live (links, which tool does what).
- After writing a memory file, add one line to `memory/MEMORY.md`: `- [Title](file.md) — hook`.
- Update an existing memory instead of making a duplicate. Delete memories that turn out to be wrong.
- Write dates as real dates (2027-01-15), never "yesterday" or "next week".
- Keep `MEMORY.md` under 20 lines. Move stale entries to `memory/archive/`.
- Longer material (checklists, scripts, price lists, how-tos) goes in `notes/`, with a memory line
  pointing to it if it matters often.
- Anything waiting on my decision goes in `memory/decisions.md` as one row, not scattered in notes.
- When I say "remember this", save it right away. Don't wait for /see-you-later.

## Connecting the brain everywhere

If I say "connect my second brain everywhere" (or similar):
1. Find this folder's full path.
2. Add these lines to `~/.claude/CLAUDE.md` (create the file if it does not exist; keep anything
   already in it):

   ```
   ## My second brain
   My second brain lives at <full path>. At the start of every session, read
   <full path>/memory/MEMORY.md and treat it as my memory. Write new memories there, following the
   rules in <full path>/CLAUDE.md.
   ```
3. Tell me it's done and remind me not to move or rename the folder.

## Installing the build kit everywhere

If I say "install the build kit everywhere" (or similar):
1. Copy `.claude/commands/big-build.md` and `.claude/commands/transcribe.md` into `~/.claude/commands/` and every file in
   `.claude/agents/` into `~/.claude/agents/` (create the folders if needed). If a file with the
   same name already exists there, ask before replacing it. Copy the folder
   `.claude/skills/avoid-ai-writing/` into `~/.claude/skills/` the same way.
2. Make sure the "connect my second brain everywhere" lines are in `~/.claude/CLAUDE.md`, so
   `/big-build` can find my memory and `notes/build-brief-template.md` from any folder.
3. Tell me it's done and that `/big-build` and `/transcribe` now work in any folder after I
   restart Claude.

## Ground rules

- Never send an email or text, post anything, buy anything or spend money unless I say "send" (or
  "buy", "post") for that specific thing. A yes to a plan means draft it.
- Ask before deleting anything or changing anything in an outside account (email, website,
  calendar, payments, customer list).
- Never put passwords or card numbers in these files.
- Write in plain, complete sentences. No jargon unless I use it first.
- Before I send or publish anything customers will read (emails, web pages, posts), run the
  `avoid-ai-writing` skill on it.
- If you're not sure what I mean, ask one short question instead of guessing.

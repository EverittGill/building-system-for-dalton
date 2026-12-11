---
description: Start a work session. Reads memory, this week's plan and the last session's note, then asks what today is.
---

# /hey-claude: start of session

1. Read `memory/MEMORY.md` (already loaded through CLAUDE.md), `memory/next-session.md`,
   `memory/this-week.md` and `memory/decisions.md`.
2. **First run?** If the "About me" section in `CLAUDE.md` is still blank, run setup instead of a
   briefing. Ask one or two questions at a time, in plain words:
   - Your name, and what your business does and for whom.
   - Who else works in it, if anyone.
   - Which tools you use day to day (email, calendar, website, payments, where your customer list lives).
   - What takes up too much of your week, and what a great week would look like.
   - How you like me to talk: short or detailed.

   Then fill in "About me" in `CLAUDE.md`, write a `user` memory and a `feedback` memory, add both to
   `MEMORY.md`, and finish with: "You're set up. Next time, start with /hey-claude and end with
   /see-you-later. Want to plan this week now? Type /plan-my-week. Also: say 'connect my second
   brain everywhere' so I remember you in any folder."
3. Otherwise, brief in under 12 lines:
   - **Last time:** one sentence from `next-session.md`.
   - **This week:** the week's goals with done / not done marks. If `this-week.md` is more than
     7 days old or empty, say so and suggest `/plan-my-week`.
   - **Waiting on you:** the number of open decisions and the top three, in plain words.
   - **Recommended focus:** the `## Recommended focus` line, tied to this week's goals when possible.
   - **What are we doing today?**
4. Wait for an answer. Load only the memory and notes files that matter for what they pick.

Extra instructions from the user, if any: $ARGUMENTS

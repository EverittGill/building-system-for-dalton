---
description: Build a whole product (an app, a subscription service, a portal) in one run. Claude plans the pieces with you, checks every login and key first, hands each piece to its own builder agent, has reviewer agents try to break the result, and ends with a plain hand-off note. Usage: /big-build <what to build, or the path to a brief file>
---

# /big-build: build a whole product with a team of agents

You (this session) are the **orchestrator**. You plan, write briefs, read what the builders hand
back and keep the owner informed. You do not write the product code yourself; builder agents do.
Use the strongest model available for every builder and reviewer.

The owner is the person typing. Read `CLAUDE.md` and `memory/MEMORY.md` for who they are. If this
folder has no `memory/` folder, use the second brain named in `~/.claude/CLAUDE.md` for every
`memory/` and `notes/` path below. Build the product in its own folder and git repository, never
inside the second brain; `build-runs/` lives in the product's folder.

## The playbook (show it to the owner in a few lines before you start, and ask if they want it)

1. **A crude version working end to end first.** Get the whole path running (sign up, pay in test
   mode, use the main feature, get the result) in the first day, before polishing any part.
   Things that only work in tests break on their first real run.
2. **A one-command fake customer before the features**, so nobody has to sign up or pay by hand to test.
3. **Prototype, then harden only what reality breaks.** Heavy reviews before anything runs catch little.
4. **Add safety checks after a real failure**, not before. Guessed-at safety machinery blocks real work.
5. **One build at a time.** Parallel builds in the same folder collide.
6. **Alerts, not babysitting.** If it needs the owner awake at 2 a.m., it isn't done.
7. **Done means checked on the live thing**, not "the tests are green".
8. **Check every login and key before starting** (step 2 below). A key in a file is not a working
   key until a real call with it succeeds.

## Rules

1. **Pre-flight with the owner first.** Never start building on a missing key or account.
2. **One builder per folder.** Two builders on the same code use separate git worktrees on their own
   branches and merge at the end, after the full test suite passes.
3. **Reuse before you write.** Before a builder writes something, check whether a library, service
   or existing piece of the owner's code already does it (payments: Stripe Checkout and its
   customer portal; logins: the host's or a known auth library; email: a known sending service).
   Say what is being reused in the brief.
4. **Reviewers before "done".** Every piece is checked by `review-tester` (tries to break it, with
   evidence). Anything a person sees is also checked by `review-design` (screenshots at phone,
   tablet and desktop width). Anything a customer touches is also checked by `review-customer`
   (reads it as the buyer). Run `review-simplify` on the plan before building and once at the end.
   The builder answers each reviewer item "done" or "declined, because ..." in `REVIEWS.md`.
   Every page, email and message a customer reads also gets a pass with the `avoid-ai-writing`
   skill before `review-customer` sees it.
5. **Receipts, not claims.** Every piece has a folder `build-runs/<run>/<piece>/` with screenshots,
   `REVIEWS.md`, `NOTES.md`, `NEEDS-OWNER.md` (exact steps only the owner can do) and the test counts
   the builder measured. "It works" must name the file, link or command output that shows it.
6. **Safety.** Nothing reaches a real customer, no real charges (Stripe test mode only), no new
   paid services, nothing deleted and no live site changed, unless the owner said yes to that
   specific thing. Anything blocked goes into `NEEDS-OWNER.md` as an exact step for the owner.
7. **Build your own version, not a copy.** When the goal is "something like a product I pay for",
   build the features and the job it does. Never copy its name, logo, design, text or code.

## Steps

1. **Read.** The owner's brief (the text after the command, or the file it names), `CLAUDE.md`,
   `memory/MEMORY.md` and `memory/this-week.md`. If there is no brief, interview the owner with
   `notes/build-brief-template.md`, a few questions at a time, and save the answers as
   `build-runs/<run>/BRIEF.md`.
2. **Pre-flight, in one message to the owner:**
   - The product in one line (who pays, for what, how they get it).
   - Every account, key and host the build needs (for example: GitHub, a host such as Vercel,
     Cloudflare, Render or Fly, a database, Stripe test keys, an email sender, a domain), each with
     OK or MISSING after a real test call. Each MISSING item becomes an exact step for the owner now.
   - The plan: the pieces (for example: database and logins, payments, the main feature, the
     customer dashboard, emails, the marketing page), and for each one the folder it owns, its
     "done" line and its reviewers.
   - The playbook question and a time box.
   Wait for the owner's go.
3. **Plan review.** Run `review-simplify` on the plan. Cut what nobody asked for. Show the owner
   the cuts in one short list.
4. **Survey (read-only).** If there is existing code, have an `Explore` agent map what exists and
   what to reuse, so briefs start from facts.
5. **Build the skeleton first:** one builder gets the whole path working end to end, crudely, with
   the fake-customer command. Then spawn one builder per remaining piece (in one message when they
   own different folders). Each brief follows the template below and stays under about 2,500 words.
6. **On each hand-back:** open its receipts yourself (look at two screenshots), pass findings that
   affect other pieces to the builders still running, add the owner's decisions to
   `build-runs/<run>/DECISIONS.md` (each with a suggested default) and update `HANDOFF.md`.
   Commit with explicit file paths.
7. **Close the run:** run `review-simplify` for the final cut, then `review-tester` on the whole
   path from sign-up to result. Finish `build-runs/<run>/HANDOFF.md`:
   - what works now, with links;
   - the owner's steps, in order;
   - the decisions, each with a default;
   - what did not get done, and why;
   - lessons for next time.
   Add the decisions to `memory/decisions.md`, write a memory about the product, update
   `memory/next-session.md`, and brief the owner from `HANDOFF.md` in plain words.

## Builder brief template (one per piece)

```
You are the <PIECE> builder for <product>. You own <folder and branch>; you may change only <paths>.
Other builders own <...>; do not touch their files.
## What the owner said (their words)
## Facts (checked): what exists, what to reuse, where the data and keys are, test counts today
## Build, in order: 1. ... 2. ... Then tests (report real counts), then reviewers: <which> before "done".
## Commit rules: explicit paths only, never `git add -A`, never commit keys or .env files.
## Receipts: build-runs/<run>/<piece>/ with screenshots, REVIEWS.md, NOTES.md, NEEDS-OWNER.md
## Safety: Stripe test mode only, nothing reaches a real customer, no new paid services, no deletions.
Hand back a short report: what changed, test counts, reviewer verdicts, commits, owner steps,
what is unfinished and why.
```

Extra instructions from the owner, if any: $ARGUMENTS

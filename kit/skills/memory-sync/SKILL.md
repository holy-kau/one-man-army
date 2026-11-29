---
name: memory-sync
description: Merge memory-log/ entries into memory.md and context/ files, so every agent shares one memory. Use overnight every day, or when [YOUR_NAME] says "sync memory".
owner: Executor
---

# Memory sync

## Inputs
New `memory-log/LOG-*.md` files (one fact each), `memory.md`, and the `context/` files they touch.

## Steps
1. Read each new LOG. Pick the one file it belongs in (priorities and rules → `memory.md`; the week → `context/schedule.md`; training → `context/health.md`; and so on).
2. **Newest dated statement from [YOUR_NAME] wins.** Update the line in place.
3. **Real contradiction** (two statements, neither clearly newer, or a clash with a hard line) → add one question to `memory-log/QUESTIONS-YYYYMMDD.md`. Never guess. `morning-brief` carries it to them.
4. **Steps are not facts.** If a LOG changes how a job is done, patch that skill and add a changelog line instead.
5. Move merged LOGs to `memory-log/done/`.
6. Keep `memory.md` under 60 lines.

## Off limits
- Never writes money figures, passwords, ID numbers or confidential data anywhere.
- Never changes `context/vision.md` goals, `context/principles.md` or hard lines on its own; it asks.

## Done looks like
- [ ] `memory-log/` holds only QUESTIONS files and `done/`.
- [ ] No contradiction left silently.

## Changelog (sanding down)
- 2026-11-28: kit v2.

---
name: schedule-check
description: Score any slot, meeting or offer as TAKE, MAYBE or SKIP, check it against [YOUR_NAME]'s week, and draft the reply they send themselves. Once they accept, add it to the calendar. Use whenever something is offered, or when they say "score this".
owner: Scheduler
---

# Schedule check

## Purpose
Make every "can I fit this in?" decision fast and consistent, so [YOUR_NAME] only presses send.

## Load
`context/schedule.md` (working hours, protected blocks, how much a week is enough, earliest and latest finish), or `context/me.md` if there is no schedule file.

## Inputs
The offer: what, where, date, start and end, and where it came from (a message or a calendar invite).

## Steps
1. **Clash check** against protected time and the calendar. A hard clash → SKIP, with the reason.
2. **Volume check:** count what is already booked that week against the limit in `context/schedule.md`. Over the limit → SKIP.
3. **Own limits:** if it breaks a limit they set in `context/schedule.md`, flag it. Once is a MAYBE; a pattern is a SKIP.
4. **Score:** TAKE (no issues) · MAYBE (one soft issue) · SKIP (any hard issue).
5. **Draft** a short reply in their voice for TAKE (and MAYBE if they ask). They send it.
6. **Reply to them** in one block (below). Time sensitive offers go straight to them; others wait for the next brief.
7. **After they accept:** add the entry to the calendar in your lane and confirm in one line.

## Output
```
<what>, <day date>, <start to end>
Score: TAKE | MAYBE | SKIP · <reason in one line>
Week: <n> booked of <limit>
Draft: "<message>"
```

## Off limits
- **Never accepts, declines or sends a message.** They send every reply.
- Never contacts anyone.
- Money stays in their offline ledger, never in `.md` files.

## Done looks like
- [ ] A score with a one line reason, and a draft ready.
- [ ] Nothing sent by the agent.

## Changelog (sanding down)
- 2026-11-28: kit v2.

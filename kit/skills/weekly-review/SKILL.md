---
name: weekly-review
description: The one weekly review for the whole team: score the week against [YOUR_NAME]'s aims, check the skills are working, propose next week's blocks and set the top 3. Use every Sunday, or when they ask "how did the week go?".
owner: Executor
---

# Weekly review

## Load
`context/vision.md` (goals, measures, risks), `context/principles.md`, `memory.md` (priorities), `context/schedule.md` or `context/me.md` (protected time).

## Inputs
The week's `outbox/done/` results, `inbox/done/`, the calendar, and the latest `memory-audit` RESULT.

## Steps
1. **Score the week** against the short term goal and each measure in `context/vision.md`: what moved, what didn't, the gap. Progress as decisions and actions, never figures.
2. **Skill health:** for each skill that ran: did it run on time, did it meet its "done looks like", what failed. Name missed runs. If usage logging is ON, count the week's `usage/` lines and name any skill or agent that never ran.
3. **Principles and risks:** one line per principle broken, if any, and any risk from `context/vision.md` showing up. **Team check:** any agent drifting outside its skills, or two agents doing the same job → flag it.
4. **Without the skill (first week of the month):** pick one skill and run its task once without it. If the result is as good, propose trimming the skill.
5. **Next week:** the top 3 priorities (at most), each with an owner and a date, and any study or deep work blocks proposed for approval. Blocks fit outside protected time.
6. File `outbox/RESULT-executor-YYYYMMDD-weekly-review.md` with status `needs-approval` for the blocks. The next `morning-brief` carries the top 3; `calendar-keeper` places only the blocks they approve.

## Off limits
- No figures. No changes to aims or hard lines; propose only.
- Never writes to the calendar.

## Done looks like
- [ ] Top 3 for next week, each owned and dated.
- [ ] Every skill that failed this week has a fix proposed.

## Changelog (sanding down)
- 2026-11-28: kit v2.

---
name: weekly-review
description: Weekly review against the goal: counts, what worked, one cut, next week's top 3.
owner: Chief of Staff
---

# Weekly review

## Load
`user/state.yaml` or root `state.yaml` (goal, counts, open items), `logs/runs.jsonl` if kept (last 7 days), last week's review in `outbox/`.

## Steps
1. Counts: this week against last week, from `state.yaml`. No invented numbers.
2. Runs: failures and skipped runs from the log, if kept. One line each.
3. What moved the goal, what did not.
4. One cut: a task, routine or skill to stop. One experiment for next week.
5. Top 3 for next week, each tied to the goal.
6. Draft `state.yaml` changes as `Sync state: <fact> (<date>)` lines for the user's yes.

## Output
`outbox/RESULT-weekly-review-<YYYYMMDD>.md`, status `needs-approval`, under 30 lines.

## Off limits
No money figures. Never changes anchors without a yes.

## Done
- [ ] Counts sourced, one cut, one experiment, top 3.

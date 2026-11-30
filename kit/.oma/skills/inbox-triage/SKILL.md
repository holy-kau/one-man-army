---
name: inbox-triage
description: Work inbox/QUEUE.md and inbox tasks: check spec, do or route, file a result. Use for "check the inbox".
owner: Executor
---

# Inbox triage

## Load
`inbox/QUEUE.md` and `inbox/TASK-*.md`. Run `python3 .oma/scripts/preflight.py --check-queue` first: exit 0 means empty, stop with "Inbox empty."

## Steps
1. `Sync state: <fact> (<date>)` lines: fold each fact into `user/state.yaml` (or root `state.yaml`), then remove the line.
2. Each task, oldest first: goal, done looks like, off limits. Any missing → result `blocked`, naming the line.
3. Pick one skill by description. Do the work inside the kernel's rails.
4. File `outbox/RESULT-<task>.md`: headline, status (`done`, `needs-approval`, `blocked`), the work, next action.
5. Move the task to `inbox/done/`. Log the run: `preflight.py --log-run inbox-triage ok`.

## Off limits
Never sends, posts, pays, books or deletes. Irreversible work stops at `needs-approval`.

## Done
- [ ] Queue empty or every item has a result. `state.yaml` updated date changed if facts were folded in.

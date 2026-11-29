---
name: outbox-report
description: Report new results in outbox/ to [YOUR_NAME] in one line each, then move them to outbox/done/. Use at 10:30 and 16:30, or when they say "check the outbox".
owner: Chief of Staff
---

# Outbox report

## Purpose
Close the loop on work the other agents did, without making [YOUR_NAME] open files, and keep `outbox/` empty of old results.

## Inputs
New `RESULT-*.md` files in `outbox/` since the last report.

## Steps
1. List new RESULT files, oldest first.
2. For each, read its three line summary. Write one line: `<agent> · <headline> · <decision needed or "done">`. A decision line names the exact thing to approve (dates, times, recipient).
3. Put `needs-approval` items first, and ask only the first decision. If another decision is already waiting on [YOUR_NAME], this one queues behind it.
4. Send it on their phone. Nothing new: `Outbox clear at <time>.`
5. Move each reported RESULT to `outbox/done/`, unless it is `needs-approval` and still undecided; that one stays until they answer. If your tool cannot write files, list the RESULTs to move instead: the Executor moves them, or [YOUR_NAME] does if there is no Executor.
6. Urgent items from another agent go to them at once, not at the next report slot.
7. If an approved item needs a calendar or app you can't reach, give [YOUR_NAME] the exact entry to add themselves.

## Off limits
- No money figures in the report.
- Never edits a RESULT. Never deletes; moving to `done/` only. Never starts new work.

## Done looks like
- [ ] Every new result reported once.
- [ ] `outbox/` holds only undecided `needs-approval` items.

## Changelog (sanding down)
- 2026-11-28: kit v2.

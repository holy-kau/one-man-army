---
name: inbox-processor
description: Process every TASK in inbox/: check the spec, do the work with the right skill, file a RESULT, move the task to inbox/done/. Use at 10:00 and 16:00, or when [YOUR_NAME] says "check the inbox".
owner: Executor
---

# Inbox processor

## Inputs
`inbox/`, excluding `done/` and `_TEMPLATE.md`.

## Steps
1. List tasks, oldest first. Skip any already answered (a matching `outbox/RESULT-<task name>` exists) and move it to `inbox/done/`. Files starting `EXAMPLE-` never count as an answer.
2. **Spec check:** goal, done looks like, off limits. Any missing → a RESULT with status `blocked`, naming the missing line, back to whoever filed it.
3. **Format check:** a task saved as a Google Doc or Word file breaks the Markdown rule. Process it anyway, and add a Lessons bullet naming the writer.
4. **Pick the skill:** scan `skills/` names and descriptions, load the one that fits, and only the `context/` file it names. No skill fits and the job will repeat → do it once, then offer `new-skill-from-chat`.
5. **Do the work** inside `security.md`. Anything irreversible stops at a draft with status `needs-approval`.
6. **File** `outbox/RESULT-<task name>.md`: three line summary (headline, goal served, decision needed), status, confidence, one next action, the work, then Lessons and spec updates (at most three bullets).
7. **Move** the task to `inbox/done/`. If the tool can't move it, list it in the RESULT for Chief of Staff to move.
8. Duplicates: answer once and note the duplicate.

## Off limits
- Never sends, posts, pays, books or deletes. Those wait for a yes.
- Money tasks: the RESULT says "see offline ledger" and holds no figures.

## Done looks like
- [ ] Every task has a RESULT or a `blocked` reply.
- [ ] `inbox/` holds only tasks still being worked.

## Changelog (sanding down)
- 2026-11-28: kit v2.

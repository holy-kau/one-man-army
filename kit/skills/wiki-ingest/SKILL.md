---
name: wiki-ingest
description: File knowledge worth keeping (papers, research results, notes and ideas) into [YOUR_NAME]'s knowledge base, separate from the agent folder, and sort the week's ideas. Use once a week, or when they say "file this to the knowledge base".
owner: Executor
---

# Wiki ingest

## Purpose
The agent folder is for work in progress; the knowledge base is for what is worth keeping. This skill moves the keepers across, so the agent folder stays lean and nothing good is lost.

## Load
`context/me.md` (where the knowledge base lives: a folder such as `knowledge/`, a note app vault, or a drive folder).

## Inputs
The week's `outbox/done/` results marked worth keeping, the daily digest's item of the day, and any notes [YOUR_NAME] dropped in the knowledge base's inbox (for example `knowledge/inbox/`).

## Steps
1. List candidates. Keep only what will still matter in three months.
2. For each: one note per idea, titled plainly, with a two line summary, the source link, and links to related notes already in the knowledge base.
3. Ideas: sort each into keep (filed), test (proposed as a task) or drop (listed in the RESULT, not deleted).
4. File `outbox/RESULT-executor-YYYYMMDD-wiki-ingest.md`: what was filed, what is proposed, what was dropped.

## Off limits
- No confidential or client data, money figures or passwords in the knowledge base.
- Never deletes a note. Never edits a note [YOUR_NAME] wrote themselves; add a linked note instead.

## Done looks like
- [ ] Every keeper filed once, linked and sourced.
- [ ] Ideas sorted into keep, test or drop.

## Changelog (sanding down)
- 2026-11-28: kit v2.

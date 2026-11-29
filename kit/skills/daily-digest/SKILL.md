---
name: daily-digest
description: The daily learning digest. Part A (Research desk) builds a 15 minute pack of what is new in the fields [YOUR_NAME] cares about; part B (Learning) screens it and sends the key points, a verdict and the link. Use daily: A by 15:30, B in the evening. With no Research desk, Learning does both parts.
owner: Research desk (part A), Learning (part B)
---

# Daily digest

## Purpose
Keep [YOUR_NAME] at the frontier of their field in 15 minutes a day.

## Load
`context/learning.md` (the fields and topics, and what to skip).

## Part A: build (Research desk, filed by 15:30)

### Inputs
`context/learning.md`, an optional paper log in `roadmap/` or the place `context/learning.md` names, and the last seven packs (to avoid repeats).

### Steps
1. **One item of the day:** a paper, report or talk, primary source, recent if possible. Add a line to the paper log: date, title, source, one line takeaway, link.
2. Pick three to five more items across the topics in `context/learning.md`. Primary sources over news.
3. Each item: a two line summary, why it matters to them, confidence, full citation.
4. **Radar** (up to three lines): changes in their field or in the tools they use. "Nothing new" is a valid line.
5. File `outbox/RESULT-research-desk-YYYYMMDD-daily-digest.md`: three line summary, the items, the radar, numbered citations, and at most three Lessons and spec updates.

## Part B: screen and send (Learning, in the evening)
1. Open today's pack. If none is filed by the evening, send the item of the day's key points instead, and log the miss to `memory-log/` so it is visible.
2. Check: is each claim cited, is each citation real and primary, is it relevant to what they are studying?
3. Send on their phone: three key points, a verdict (read now, skim, or skip) and the link.
4. `outbox-report` then treats the pack as reported and moves it to `outbox/done/`.

## Off limits
- Never invent a citation. Separate fact from inference.
- No confidential data, no money. Never signs up for anything.

## Done looks like
- [ ] Pack filed on time, readable in 15 minutes, every item cited.
- [ ] They got three points, a verdict and the link the same evening.

## Changelog (sanding down)
- 2026-11-28: kit v2.

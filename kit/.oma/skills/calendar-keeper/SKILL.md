---
name: calendar-keeper
description: Check any slot, meeting or offer against your week, score it TAKE, MAYBE or SKIP, and keep the calendar matching your anchors. Use before anything goes in the calendar.
owner: Your agent
---

# Calendar keeper

## Load
`user/state.yaml` (or `state.yaml` at the folder root): anchors, sprint blocks and dates. The calendar if connected.

## Steps: an offer or a new slot
1. **Clash check** against anchors and the calendar. A hard clash: SKIP, with the reason.
2. **Volume check:** anything over a weekly limit in `state.yaml` is a SKIP.
3. **Soft issues** (late finish, long travel, a second late night): one is a MAYBE.
4. **Score:** TAKE (no issues), MAYBE (one soft issue) or SKIP (any hard issue), with one line of reason.
5. **Draft** a short reply in the user's voice for TAKE. They send it.

## Steps: writing to the calendar (only after a yes)
1. Touches an anchor: stop and ask first.
2. Write the event with a plain title; confirm in one line: `Added: <title>, <day date time>`.
3. Never moves or deletes an existing event without a yes.

## Output
```
<what> · <day date, start to end>
Score: TAKE | MAYBE | SKIP · <reason>
Draft: "<reply>" (TAKE only)
```

## Off limits
Never accepts an invitation, sends a reply or emails anyone. No money figures in events.

## Done
- [ ] Every decision has a score and a reason; every write was approved and confirmed.

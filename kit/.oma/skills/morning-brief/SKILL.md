---
name: morning-brief
description: Daily brief of only what needs the user today. Use each morning or when asked "anything I need to know?".
owner: Chief of Staff
---

# Morning brief

## Load
`user/state.yaml` (or `state.yaml` at the folder root): anchors, dates, open items. The calendar if connected.

## Steps
1. Decisions waiting: each `needs-approval` item, one line with the yes or no needed. More than one: give the count, ask only the first.
2. Today against anchors in `state.yaml`: flag real clashes only.
3. Deadlines in the next 72 hours from `state.yaml` dates.
4. First day of the week: the top 3 from the last weekly review.
5. Cut everything else.

## Output
```
<HH:MM> · <Day DD Mon>
Decision: <item> → <yes or no>, with your pick
Clashes: <none | item | not checked, no calendar>
Next 72h: <item, date>
```
Nothing needs them: `<HH:MM> · Nothing needs you today.`

## Off limits
No money figures ("see offline ledger"). Never moves a calendar event; only flags. Never invents an event.

## Done
- [ ] Ten lines or fewer, every line needs action or awareness today.

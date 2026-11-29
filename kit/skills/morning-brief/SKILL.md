---
name: morning-brief
description: Write the daily morning brief for [YOUR_NAME], carrying only what needs them today. Use every morning at 07:00, or when they ask "anything I need to know?".
owner: Chief of Staff
---

# Morning brief

## Purpose
One short message that answers **"does [YOUR_NAME] need to know anything today?"** If the answer is no, say so in one line.

## Load
`context/me.md` (protected time), and `context/schedule.md` if it exists.

## Inputs
- The calendar: today and the next 72 hours.
- `outbox/` items marked `needs-approval`.
- Open `memory-log/QUESTIONS-*.md` files.
- On the first day of the week: the top 3 from the latest weekly review in `outbox/`, and any risk from `context/vision.md` it flagged.

## Steps
1. List decisions waiting: every `needs-approval` RESULT and open question. One line each, with the yes or no needed. If more than one is waiting, give the count and ask only the first.
2. Check today's calendar against protected time. Flag real clashes only.
3. List deadlines in the next 72 hours.
4. First day of the week only (Monday, unless `context/me.md` names another day): add the top 3 from the weekly review.
5. Cut anything that doesn't need them today. It waits for `outbox-report` or the weekly review.
6. Send it on their phone, or reply in chat if no phone channel is set up. Ten lines or fewer.

## Output
```
<HH:MM> · <Day DD Mon>
Decision: <item> → <yes or no, or A or B>, with your pick and why   (and "n more waiting")
Clashes: <none | item | not checked, no calendar>
Next 72h: <item, date | not checked, no calendar>
[first day of the week] This week's top 3: …
```
Nothing needs them: `<HH:MM> · Nothing needs you today.` The time is when it runs: 07:00 on schedule, or now if they ask.

## Off limits
- No money figures. Write "see offline ledger".
- No news, study content or long lists; those have their own skills.
- Never moves a calendar event; only flags. Never invents an event.

## Done looks like
- [ ] Every line needs an action or awareness from them today.
- [ ] Ten lines or fewer, one decision asked.

## Changelog (sanding down)
- 2026-11-28: kit v2.

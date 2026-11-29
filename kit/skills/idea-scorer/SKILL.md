---
name: idea-scorer
description: Score options (projects, offers, opportunities, big purchases of time) with one fixed rubric, then recommend one pick and a cut list. Use when [YOUR_NAME] faces a choice between several options, or says "score this idea".
owner: Executor
---

# Idea scorer

## Purpose
Make big choices the same way every time, against the goals in `context/vision.md`, so the decision is about the options and not about the mood of the day.

## Load
`context/vision.md` (goals, risks, hard lines) and `context/principles.md`.

## Inputs
The options, one line each, and any facts [YOUR_NAME] has already gathered. Cited research can go to the Research desk first.

## Steps
1. **Hard lines first.** Any option that breaks a hard line in `context/vision.md` or `security.md` is out, with the reason. No score.
2. **Score each remaining option from 1 to 5** on the same five questions:
   - **Goal fit:** how directly does it move the short term goal?
   - **Speed:** how soon could it show a first real result?
   - **Downside:** how small and capped is the loss if it fails? (Small, capped, reversible scores high.)
   - **Upside:** how large could it get?
   - **Fit:** does it suit the time, skills and energy [YOUR_NAME] actually has?
3. Add the scores. Note any tie, and which principle breaks it.
4. **Recommend one.** Then a cut list: the options to drop now, each with a one line reason.
5. File `outbox/RESULT-executor-YYYYMMDD-idea-score.md` with status `needs-approval`. The choice is theirs.

## Off limits
- Never commits time, money or a public step. Scores inform; [YOUR_NAME] decides.
- No money figures in the shared folder. Write "see offline ledger".
- Never invents market facts; mark anything unverified.

## Output
A table: option, the five scores, total, one line note. Then the recommendation and the cut list.

## Done looks like
- [ ] Every option scored on the same five questions, or ruled out by a hard line.
- [ ] One pick and a cut list.

## Changelog (sanding down)
- 2026-11-28: kit v2.

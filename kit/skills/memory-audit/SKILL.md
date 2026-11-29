---
name: memory-audit
description: Weekly housekeeping of the shared folder (memory.md, context/, skills/, root files, inbox, outbox, memory-log): cut stale lines, fix contradictions, and turn the week's Lessons bullets into skill patches and one proposal. Use once a week, or when [YOUR_NAME] says things feel out of date.
owner: Executor
---

# Memory audit (weekly housekeeping)

## Inputs
`memory.md`, `context/vision.md` and `context/principles.md`, every `context/*.md` touched this week, root files, `skills/`, open `inbox/` and `outbox/` files, `memory-log/`, and the week's "Lessons and spec updates" bullets.

## Steps
1. **Check the layers:** context files hold facts only; any steps found in a context file move into a skill. Each fact lives in one file.
2. **Check the team:** flag any agent that drifted outside its skills, any task without a spec, any agent that could be a skill instead.
3. **Sand down skills:** for each Lessons bullet, patch the named skill (a guardrail, a check or an edge case) and add a changelog line. A skill unused for four weeks → propose retiring it.
4. **Audit the files:** remove stale lines (past dates, finished items); turn real contradictions into questions in `memory-log/QUESTIONS-YYYYMMDD.md`, never guesses; merge duplicates; keep `memory.md` under 60 lines; no money figures, passwords or confidential data in any shared file.
5. **Replace, don't overwrite:** rename the old file `-retired-YYYYMMDD`, move it to `_archive/`, then write the new version.
6. **Stale files:** list old inbox and outbox files for archiving. Retired copies older than 30 days: list for deletion, and delete only with a yes.
7. **One proposal:** `PROPOSAL-YYYYMMDD-spec-updates.md` for anything that changes a rule, an agent or a hard line.
8. **File** `outbox/RESULT-executor-YYYYMMDD-housekeeping.md` with a short changelog.
9. **First week of the month:** the privacy check in `security.md`, walking the access register in `tools.md`.

## Off limits
- Never deletes without a yes. Never settles a contradiction by guessing.

## Done looks like
- [ ] No open contradictions, or each is a written question.
- [ ] Every Lessons bullet is patched into a skill or carried into the proposal.
- [ ] Changelog filed in `outbox/`.

## Changelog (sanding down)
- 2026-11-28: kit v2.

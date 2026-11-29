# usage/: opt in usage counts

**Off by default.** Nothing in this folder ever leaves your folder. Turning it on or off is one line in `AGENTS.md`: `Usage logging: ON` or `Usage logging: OFF`.

## Why it exists

To see which skills and agents you actually use, so `weekly-review` can cut the rest. Counts are enough. Content is never needed.

## What an agent writes (and only this)

After each skill run or task, the agent that did it appends **one line** to its own file, `usage/log-<role>.md`:

```
YYYY-MM-DD | type | role | tool | outcome
```

Example:

```
2026-12-02 | morning-brief | chief-of-staff | gemini | done
2026-12-02 | daily-digest | learning | claude | needs-approval
```

- **type**, from this fixed list only. A skill: `morning-brief`, `outbox-report`, `calendar-keeper`, `inbox-processor`, `memory-sync`, `memory-audit`, `weekly-review`, `interview-me`, `new-skill-from-chat`, `research-brief`, `daily-digest`, `schedule-check`, `health-coach`, `lifestyle-scout`, `use-case-scout`, `idea-scorer`, `wiki-ingest`. A task with no skill: `task-schedule`, `task-learning`, `task-health`, `task-lifestyle`, `task-research`, `task-writing`, `task-other`. Your own new skills count as `task-other`.
- **role**: `chief-of-staff`, `executor`, `research-desk`, `scheduler`, `learning`, `health`, `lifestyle`
- **tool**: `claude`, `chatgpt`, `gemini`, `grok-bot`, `muse`, `copilot`, `local`, `other`
- **outcome**: `done`, `needs-approval`, `skipped`, `failed`

## What is never written

- What the task was about, its title, or any words from it.
- Names of people, clients, places, workplaces.
- Health, money, or any figures other than the date.
- Message text, file contents, links, or the time of day.

If a line would need any of these, the agent writes `task-other` and nothing else.

## What happens to the log

- It stays in **your** folder. Nobody else can see it.
- Once a week, `weekly-review` counts the lines and names any skill or agent that went unused.
- You can read, edit or delete any line at any time.

## How to turn it off

1. Change `Usage logging: ON` to `Usage logging: OFF` in `AGENTS.md` (and in `memory.md`).
2. Optionally delete the `usage/` files. That is all.

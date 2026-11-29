# HOW-WE-WORK.md · The rhythm: which skill runs when

_Every routine is a skill run by one agent. The roster and routing are in `AGENTS.md`; the rules in `security.md`. Times are in [YOUR_TIMEZONE]. The clock times below are kit defaults: change the times, not the idea._

## Rule of thumb

Watching, remembering or a quick reply → **Chief of Staff** or a specialist. Doing, writing or thinking through → **the Executor**. Cited research → **the Research desk**.

## Phrases you can use

- **"Log this"**: saves the fact to `memory-log/` now.
- **"Send to the Executor"** (to Chief of Staff): files a TASK in `inbox/` with goal, done looks like and off limits.
- **"Check the inbox"** (to the Executor): runs `inbox-processor` now.
- **"Check the outbox"** (to Chief of Staff): runs `outbox-report` now.
- **"Interview me about X"**, **"Make this a skill"**, **"Score this idea"** (to the Executor).
- **"Stop"**: the agent halts, says what it changed, and files a correction to `memory-log/`.

## The 10 minute daily habit

3 min read the morning brief and answer its decision · 2 min "log this" for anything new · 3 min hand one task to the right agent with a goal and done looks like · 2 min close one loop from the outbox.

## Daily

| Time | Agent | Skill |
|---|---|---|
| 07:00 | Chief of Staff | `morning-brief` |<!--lane:chief-->
| 10:00 and 16:00 | Executor | `inbox-processor` |<!--lane:executor-->
| 10:30 and 16:30 | Chief of Staff | `outbox-report` |<!--lane:chief-->
| by 15:30 | Research desk | `daily-digest` part A |<!--lane:research-->
| evening | Learning | `daily-digest` part B |<!--lane:learning-->
| evening before a session | Health | `health-coach` (plan) |<!--lane:health-->
| whenever a slot is offered | Scheduler | `schedule-check` |<!--lane:scheduler-->
| overnight | Executor | `memory-sync` |<!--lane:executor-->

## Weekly

| When | Agent | Skill |
|---|---|---|
| Sunday, before the review | Executor | `memory-audit` (housekeeping) |<!--lane:executor-->
| Sunday | Executor | `weekly-review` (the one review) |<!--lane:executor-->
| After the review | Chief of Staff | `calendar-keeper` (next week's approved blocks) |<!--lane:chief-->
| Before the review | Chief of Staff | `use-case-scout` |<!--skill:use-case-scout-->
| Once a week | Executor | `wiki-ingest` |<!--skill:wiki-ingest-->
| One evening a week, 90 min | You + Executor | Build or sand down one skill |

## Monthly and quarterly

| When | Who | What |
|---|---|---|
| First week of the month | You + Executor | Privacy check: walk the access register in `tools.md` (`security.md`) |
| First week of each quarter | You + Executor | Goal review against `context/vision.md`: short, medium and long term. You change goals and principles; the Executor updates the files |

## How to schedule a skill in your tool

| Tool | Where |
|---|---|
| Claude | A scheduled task whose instructions say "run skills/<name>/SKILL.md" |
| ChatGPT | A scheduled task in the agent's project |
| Gemini | A scheduled action (up to 10 active) |
| Grok Bot | A routine on the owning Bot |
| Muse | Ask Muse to do it every day at that time, then check its plan |
| None of these | A calendar reminder; when it fires, say "run <skill name>" |

Jobs that need your own computer awake (anything local first) wait if it is asleep, and say so. They never fall back to a cloud tool.

## Standing habits

- **Turn on one skill at a time.** The morning brief in week one, and live with it before adding anything.
- **Filing tasks:** only when you clearly ask, or the task is unmistakable. Markdown only. Goal, done looks like, off limits. No money figures.
- **Redesign before automating.** Say what is broken in the manual version first.
- **Lessons loop:** every RESULT ends with up to three Lessons and spec updates bullets; `memory-audit` turns them into one proposal; skills get sanded down.
- **Disagreement:** each agent states its view in one line. You decide.

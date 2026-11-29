# skills/

**Few agents, great skills.** A skill is how one job is done, written down once: the steps, the checks, what is off limits, and what done looks like. Every agent can read every skill; the owner named at the top runs it. One folder per skill, each with a `SKILL.md`.

Every `SKILL.md` starts with three lines:

```
---
name: the-skill-name
description: What it does and exactly when to use it. This line decides whether the skill ever runs.
owner: the agent that runs it
---
```

**Core:** the Chief of Staff and Executor skills (brief, outbox, calendar, inbox, memory, review, interview, make a skill). **With each agent you add:** its own skills. **Optional extras:** `use-case-scout`, `idea-scorer`, `wiki-ingest`. Start with the core and add by need.

The full index, with owners and when to use each, is in `AGENTS.md`. When the times are fixed, they are in `HOW-WE-WORK.md`.

## Rules

- **Do it once by hand first.** Add a skill only after the job has worked at least once ("make this a skill" runs `new-skill-from-chat`).
- **A new job is a new skill, not a new agent.**
- **Facts stay in `context/`.** A skill names the one context file it needs; it never copies facts in.
- **Sand down.** When a skill misfires, the RESULT's Lessons bullet names it, and `memory-audit` patches it with a changelog line.
- Only the Executor edits skills. Other agents propose changes in a RESULT.

Some tools read skills automatically (for example Claude reads a `skills` or `.claude/skills` folder). Others need you to say "follow skills/<name>/SKILL.md". Either works.

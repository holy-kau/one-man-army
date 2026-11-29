---
name: new-skill-from-chat
description: Turn a job that just worked into a reusable skill ("do it once, then skillify"). Use when a task went well and will repeat, or when [YOUR_NAME] says "make this a skill".
owner: Executor (other agents propose; the Executor writes)
---

# New skill from chat (the sanding down loop)

## Rules
- **Do it once by hand first.** No skill for a job that hasn't worked yet.
- **Redesign first.** If the job was clumsy by hand, fix the steps before writing them down. Automating a bad process makes it fail faster.
- **Few agents, great skills.** A new job becomes a skill, never a new agent.

## Steps
1. Re-read the conversation. Keep the steps that produced the result, and every correction [YOUR_NAME] made (corrections are the most valuable lines). Drop the false starts.
2. Copy `skills/_template/SKILL.md` to `skills/<short-name>/SKILL.md`.
3. **Description first:** what it does and exactly when to use it, in one or two sentences. Agents match requests against this line; vague means never used.
4. Fill in: owner, load (the one context file it needs; never copy facts in), inputs, numbered steps, off limits, output, done looks like, changelog.
5. Keep it short. Long material goes in a file in the same folder, linked from `SKILL.md`.
6. Test it once on a real example; fix what broke.
7. Add a row to the skills index in `AGENTS.md`, and the time to `HOW-WE-WORK.md` if it is scheduled.
8. Next time it misfires, add a guardrail and a changelog line. That is sanding down.

## Done looks like
- [ ] A fresh agent could run it with no chat history.
- [ ] Listed in the `AGENTS.md` skills index.

## Changelog (sanding down)
- 2026-11-28: kit v2.

# Changelog

Every change to the One Man Army kit and its setup page, newest first.

## v2 · 29 Nov 2026

**Few agents, great skills.** The kit now follows one loop: Goal, Observe (context and skills), Think, Act (tools), Result.

- **One shared skills library.** Every job is a `skills/<name>/SKILL.md` with a name, a description, an owner and a test for done, instead of one agent per job. 17 skills plus a template.
- **The team.** Chief of Staff and Executor, with Research desk, Scheduler, Learning, Health and Lifestyle as specialists you pick.
- **The approval model.** Agents draft, you approve, then they act. A draft or silence is never a yes.
- **Foundation files.** `context/brief.md`, `context/vision.md` and `context/principles.md`, read in a fixed order every session. Other context files are created by the interview when first needed.
- **One rulebook.** `AGENTS.md` is the single source of rules. The setup page writes one short install note per AI tool you pick, ending with a check: ask your Chief of Staff to "run morning-brief".
- **Renamed.** `guardrails.md` is now `security.md`, `routines.md` is now `HOW-WE-WORK.md`, the reasoning agent is now the Executor, and `study-pack` is now `daily-digest`.
- **Default rhythm.** A morning brief, the inbox and outbox twice a day, a weekly review on Sunday.
- **Tested.** Tested end to end on Claude and Grok, in chats (see `test-log.md`). Scheduled runs, Grok Bots and Gemini are not yet tested end to end. Other tools should work, not yet tested. On Gemini, agents read your folder and hand you file text to save.
- **Honest safety lines.** The setup page sends nothing; once you paste your kit into an AI, that AI's privacy terms apply. Agents never delete on their own; recovery depends on your drive's version history.
- **The practice task really runs.** The example result now sits in `outbox/done/`, so your Executor writes its own.
- **The page.** "Create your kit" is the only button. Seven short sections, with example screens marked as examples.
- **The setup page.** Ten questions, then download your kit and paste one install note. It sends nothing anywhere. Usage counts, if you switch them on, stay in your folder.

## v1 · 23 Nov 2026

- The first kit: a shared folder, a charter in `AGENTS.md`, agent cards, guardrails and routines.
- The setup page: questions about you, a team in a world you know, twelve ideas, tool suggestions and a personalised kit to download.

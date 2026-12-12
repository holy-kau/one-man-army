# Changelog

Every change to the One Man Army kit and its setup page, newest first.

## v3.2.1 · 12 Dec 2026

- **Your yes for every state change.** Facts other agents leave in the queue go into `state.yaml` only after you approve them. Scheduled and background runs change nothing on their own: they list what is waiting for you.
- **Shared folders cannot approve.** Tasks, queue lines and files that someone else can write are treated as requests. `safety-gate` holds any send, post, pay, book or publish when you are not there to say yes.
- **Safer updates.** `oma-update.sh` adds the blank `user/` templates on a first install only, so updating an existing folder no longer trips its own `user/` check.
- **Repo hygiene.** `.gitignore` keeps `.env` files, keys, certificates and `.dev.vars` out of the repo.

## v3.2.0 · 8 Dec 2026

- **One clean single-agent starter kit.** The v2 team kit (charter, agent cards, rhythm, memory and memory log, the 17 team skills, and the v2 guides) leaves the free kit; Git history keeps it.
- **Seven core skills:** morning-brief, inbox-triage, deep-work, calendar-keeper (with slot scoring), weekly-review, safety-gate, interview-me.
- **Opt-in update check** in the weekly review; nothing installs without your yes.
- **`UPGRADE-FROM-V2.md`:** one paste moves a v1 or v2 folder to v3, archiving old files.
- **`AGENTS.md`** is a four-line boot pointer for tools that read it.
- **Tested in chats** on Claude, Gemini and Grok (8 Dec), after two fixes found in testing: full dates with the year stated, and never repeating a card or ID number back. See `kit/test-log.md`.

## v3.1.0 · 4 Dec 2026 (not released on its own; part of v3.2.0)

- **Free starter only.** The public kernel keeps `KERNEL.md`, five core skills, the install prompt, the updater and blank `user/` templates. Automation tooling moved to the paid pack; every core skill works with no script.

## v3.0.0 · 1 Dec 2026 (not released on its own; part of v3.2.0)

**A kernel you never edit, an overlay you own.** One Man Army now works out of the box on any one AI tool, free or paid, with no connectors on day one.

- **`.oma/` kernel.** `KERNEL.md` holds the loop (Goal, Observe, Think, Act, Verify), the approval rails, token economy rules and model tier routing in under 60 lines.
- **Five core skills.** `morning-brief`, `inbox-triage`, `deep-work`, `safety-gate`, `weekly-review`, each under 60 lines with a short description.
- **One paste setup.** `INSTALL-PROMPT.md` interviews you with five questions and writes `user/profile.yaml` and `user/state.yaml`.
- **`user/` overlay.** Your profile, state, skills and reference files. A user skill with the same name overrides a core one.
- **Safe updates.** `oma-update.sh` replaces `.oma/` or a pack from a release folder or tag, moves the old copy to `_archive/`, never touches `user/`, runs a self check and prints the changelog. `--dry-run` first.
- **Packs.** Add-on packs install to `packs/<name>/` with `oma-update.sh --pack`.
- **Setup page.** The kit zip now carries `.oma/` and `user/` as well.
- **Not yet tested end to end** on any AI tool; the v2 test log still covers the team kit only.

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

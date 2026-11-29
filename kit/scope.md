# One Man Army kit v2: scope

What this version is, what it is not, and what might come next.

## New in v2

- **Few agents, great skills.** Every job lives once, as a skill, in one shared library (`skills/<name>/SKILL.md`, each with `name`, `description` and `owner`). An agent is a door you talk through, not a new job.
- **One loop for every agent:** Goal → Observe (context and skills) → Think → Act (tools) → Result.
- **Three kinds of file:** `context/` says what is true, `skills/` says how, `tools.md` says what may be touched. `guardrails.md` became `security.md`; `routines.md` became `HOW-WE-WORK.md`.
- **Made to adapt.** A foundation to fill in yourself, a skills menu, and one short install note for each AI tool you pick.
- **The Executor** replaces the reasoning agent: deep work, the record, and every system with an irreversible edge.
- **The approval model:** agents draft, you approve, agents act. A draft or silence is never a yes.
- **The handoff, tightened:** a task without goal, done looks like and off limits comes back `blocked`; Chief of Staff moves reported results to `outbox/done/`; lessons from every RESULT are patched into the skills each week.
- **An access register by agent** in `tools.md`, checked monthly.

## In the kit

- A clean, installable starter: charter, security rules, rhythm, memory and context templates, and the inbox, outbox, memory log and roadmap folders.
- The setup page (a single web page) that asks about your current AI use, teaches the basics, suggests tools from your answers, and builds a personalised copy of the kit in your browser.
- Tested end to end on Claude and Grok, in chats (see `test-log.md`). Scheduled runs, Grok Bots and Gemini are not yet tested end to end. Other tools should work, not yet tested. (`tools.md`).
- Five pictures of the team: office, army, home, sports team, ward (`analogies.md`).
- Seven agent cards: Chief of Staff, Executor, Research desk, Scheduler, Learning, Health, Lifestyle.
- A foundation you fill in yourself: `context/brief.md`, `context/vision.md` (goals by term, measures, risks, hard lines) and `context/principles.md`, which starts with seven principles for you to keep, rewrite or delete.
- Seventeen starter skills (a core, one set per agent, and three optional extras) and a template for your own. The index is in `AGENTS.md`.
- `AGENTS.md` as the single source of rules, plus one short install note per AI tool you choose, written by the primer, each ending with a check.
- A practice task, so you can test the loop on day one, and an example of a finished result in `outbox/done/`.
- An **opt in** usage log (counts only) for your own weekly review, off by default.

## Deliberately left out

- Anyone's live memory, calendar, contacts, or private working files.
- A ready made shared drive to copy. You put the kit in a folder you own.
- Trading, portfolio, marketing or brand agents, and any skill tied to one person's job or schedule.
- Install scripts or one click connectors.
- Finance trackers, payroll, invoicing, or any money figures.
- Workflows that touch confidential records.
- Employer specific or regulator specific filing, other than the general reminder in `security.md`.

These were left out on purpose so anyone can install the kit without inheriting someone else's life, and without being handed something that looks more finished than it is.

## Ideas next

1. **A copy ready folder and a guided first interview** that writes the first `memory.md` and `context/me.md`.
2. **Local redaction (planned, not built).** A step that runs on your own computer and strips names, ID numbers and other identifiers before text reaches any cloud AI tool.


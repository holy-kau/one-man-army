# One Man Army

_Kit v3. Few agents, great skills. Your agents draft, you approve, they act._

## New in v3: the kernel and your overlay
- **`.oma/`** is the fixed kernel: `KERNEL.md` (one loop, the approval rails, token rules, model tiers), five core skills and the updater. Updates replace it.
- **`user/`** is yours: `profile.yaml`, `state.yaml`, your own skills and reference files. Updates never touch it.
- **Fastest start:** paste `.oma/INSTALL-PROMPT.md` into any one AI tool, free or paid. Five questions, two files, under 15 minutes. No connectors needed.
- **Update later:** `bash .oma/scripts/oma-update.sh <new-release> --dry-run`, then run it without `--dry-run`.

The rest of this folder is the full v2 team kit. It still works, and the setup page still builds it for you.

You did not build a career to chase reminders, juggle schedules and rewrite the same email three times. Yet that is where the evenings go.

Start with what you care about, not the tools. Then build a small team that takes the rest off your plate.

This kit gives you a small team of AI helpers that work for one person: you. A shared folder, a short rulebook every agent reads first, a Chief of Staff who runs the day, an Executor who does the deep work and keeps the record, a few specialists, and **one shared library of skills** that any of them can run. Agents bring you drafts. You approve. Then they act.

Picture an office. You are the owner. The Chief of Staff is the office manager. The Executor is the senior manager who does the careful work and keeps the files. The specialists are department leads. The skills are the staff handbook. The shared folder is the company files. `analogies.md` has the same team as an army platoon, a home, a sports team and a hospital ward.

This is a clean template, not a copy of anyone's life, built to be adapted: keep what fits you, change what doesn't. The fastest way in is **the setup page**, a single web page that asks how you use AI now, teaches the basics, and builds a copy of this kit made for you. Everything below is the manual route.

## The model in one picture

**Goal → Observe → Think → Act → Result**, then loop until done.

- **Goal:** every job states what done looks like and what is off limits.
- **Observe:** the agent reads the **context** (what is true about you) and the **skill** (how the job is done).
- **Think:** the model reasons.
- **Act:** with the **tools** it is allowed to touch.
- **Result:** a RESULT file in `outbox/`, ending with one lesson so the skill gets better.

Three kinds of file, three jobs: `context/` says what is true, `skills/` says how, `tools.md` says what may be touched.

## Safety first

Safety is the first feature, not an add on. Agents draft and bring you exactly what they will do; nothing is sent, paid, booked or deleted until you say yes. Sensitive data stays offline: no money, IDs or passwords in any file, and no diagnoses, medicines or anyone else's medical details (your own training and sleep notes are fine). It stays on a computer you control. Agents never click email links or open attachments. When an agent isn't sure, it stops and asks. Full rules and the off switch are in `security.md`.

## Who it is for

Busy people who want admin and follow through off their plate, without handing their life to a machine.

The rules assume some of your work is confidential, and that none of it belongs here. The kit works for anyone who wants one reporting line and clear lanes.

This is not a medical device and not professional advice. Never put confidential, client or other identifiable information in it.

## What you need

- A folder in Google Drive, OneDrive or Dropbox.
- Claude, Gemini or Grok.
- A calendar is optional.

Tested end to end on Claude and Grok, in chats (see `test-log.md`). Scheduled runs, Grok Bots and Gemini are not yet tested end to end. Other tools should work, not yet tested. `tools.md` helps you choose by what you need, honestly.

One tool is enough to start. Two tools give you a second opinion. The folder is the asset; the tools are replaceable.

## What's in the box

| File or folder | What it does |
|---|---|
| `AGENTS.md` | The charter. Every agent reads this first: the loop, the team, routing, the skills index. |
| `memory.md` | Short living memory. Only the Executor edits it. |
| `context/` | Facts about you: `brief.md` and `vision.md` first, then `principles.md`, `me.md` and one file per area. Facts only, no steps. |
| `skills/` | The shared library: one folder per job, each with a `SKILL.md`. |
| `tools.md` | The access register (what each agent may touch), and how to choose your AI tools. |
| `security.md` | The approval model, permission levels, data rules, recovery limits and the off switch. |
| `HOW-WE-WORK.md` | The rhythm: which skill runs when, phrases, the 10 minute habit. |
| `mcps.md` | What MCPs are, and which connections to add, in order. |
| `playbook.md` | The seven rules. |
| `analogies.md` | The team as an office, the army, a home, a sports team or a ward. |
| `agents/` | Reference cards for each role. |
| `inbox/`, `outbox/` | The handoff: one task per file in, one result per file out. |
| `memory-log/` | Durable facts, one per file, waiting to be merged. |
| `roadmap/` | Multi week plans, including the 4 week ramp. |
| `usage/` | Optional usage counts for your weekly review. Off by default. |
| `scope.md` | What this version includes, what it leaves out, ideas next. |

## Setup: one sitting

**1. Make your kit.** On the setup page, answer ten questions and download the zip. It holds the kit filled in with your answers, `START-HERE.md`, and one `INSTALL-<your tool>.md` for each AI tool you use. Working from this folder by hand instead? Replace `[YOUR_NAME]` and `[YOUR_TIMEZONE]` in `AGENTS.md`, `memory.md` and `context/me.md`, and use the "Instructions to paste" block on each card in `agents/` in place of an install note.

**2. Make the folder.** In Google Drive, OneDrive or Dropbox, create a folder called `One Man Army` and put the kit in, subfolders and all. Keep files as plain `.md`. If your drive turns one into a Google Doc or Word file, turn it back. No passwords, confidential or client details, or account numbers.

**3. Paste your install note.** Open `INSTALL-<your tool>.md` and follow it. It points your AI at `AGENTS.md`, which holds every agent. Finish with its check: ask for the morning brief.

**4. Turn on "ask every time".** In each tool's settings, set sending, posting, buying, booking and deleting to ask every time. Where a tool has no such setting, `AGENTS.md`'s rule still applies; don't connect sending apps to that agent. Then fill in the access register in `tools.md`. Written rule plus tool setting: two locks, not one.

**5. Get interviewed.** Say "interview me" to the Executor. It runs `interview-me`: your vision and goals first, then the brief, `me.md`, and the starter principles (keep, rewrite or delete each one). One question at a time, so you never write about yourself from a blank page.

**6. Run the practice task.** Ask the Executor to "check the inbox". It runs `inbox-processor` on `inbox/TASK-20261123-1500-example-weekly-plan.md` and a RESULT lands in `outbox/`. Then tell Chief of Staff "check the outbox". One line back means the loop is alive.

**7. Turn on one skill.** `morning-brief` at 07:00, as a scheduled task or routine in Chief of Staff's tool. Live with it for a week before adding anything. Restraint is part of the protocol.

`START-HERE.md` in your zip gives the same steps for your own tools, with each agent's first message.

## How work moves

1. You (or Chief of Staff) file one task per file in `inbox/`, using `inbox/_TEMPLATE.md`: goal, done looks like, off limits.
2. The Executor runs `inbox-processor`: picks the right skill, does the work, writes `outbox/RESULT-<task name>.md` and moves the task to `inbox/done/`.
3. Chief of Staff runs `outbox-report`: one line per new result, twice a day.
4. Anything irreversible is drafted and marked `needs-approval`. You say yes; the agent acts. One decision at a time.

A few phrases run the whole thing:

- "Log this": save a fact to `memory-log/` now.
- "Send to the Executor": put a task in `inbox/`.
- "Check the inbox" and "check the outbox".
- "Interview me about X": fill or refresh a context file.
- "Make this a skill": turn a job that worked into a skill.
- "Stop": the agent halts, says what it changed, and logs a correction.

## First week

Do not switch on every specialist on day one. That is how you end up managing your assistants. Run the morning brief, file a few real tasks, keep `memory.md` honest. Add Scheduler, Learning, Health or Lifestyle when you have a real, repeating job for them. And before adding an agent, ask whether the job is really a new skill for one you already have.

## If your work is confidential

Use this kit for your own life, study, scheduling and admin. Keep confidential or client work on the tools your workplace approves. Strip identifiers before any AI use. Read `security.md` before you connect email or a shared drive that might hold confidential or client files.

---

One Man Army kit v2 · free to share · not a medical device, not professional advice. Never put confidential or client information into any AI tool outside your employer's approved systems.

**Built by kaushik.md**

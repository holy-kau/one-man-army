# tools.md · The Tools layer: what each agent may touch

_Context says what is true. Skills say how a job is done. This file says what may be touched, and at what level. The rules for using tools are in `security.md`. Part two helps you choose your AI platforms._

## Levels

**R** read · **D** draft, or write in its own lane · **A** act, only after your yes (`security.md`) · **none** no access.

## Access register

Review it monthly in the privacy check, and remove anything unused. Every new tool gets a column, and every agent a level, **before** first use.

| Agent | Shared folder | Calendar | Email | Web search | Other tools |
|---|---|---|---|---|---|
| You | all | all | all | all | you set up every account |
| Chief of Staff | R; D `inbox/`, `memory-log/`, moves to `done/` | R, D (sole writer) | none | R | [add] |<!--lane:chief-->
| Executor | R; D root files, `context/`, `skills/`, `outbox/`, `memory-log/`; moves tasks to `inbox/done/` | R | R; D drafts; A send after your yes | R | browser: A on request · [add] |<!--lane:executor-->
| Research desk | R; D own RESULTs, `memory-log/` | none | none | R | [add] |<!--lane:research-->
| Scheduler | R; D `memory-log/` | R; D its own lane's entries | none | R | [add] |<!--lane:scheduler-->
| Learning | R; D `memory-log/` | R | none | R | [add] |<!--lane:learning-->
| Health | R; D `memory-log/` | R | none | R | a training log you choose: R, D · [add] |<!--lane:health-->
| Lifestyle | R; D `memory-log/` | R | none | R | [add] |<!--lane:lifestyle-->
| Private folder (health records, IDs) | none for every agent | | | | |

If Chief of Staff runs on a tool that cannot write files, the Executor moves reported RESULTs to `outbox/done/`; with no Executor, you move them and Chief of Staff lists which.

Several agents in one tool account share its logins. If they do, give them the access of the most limited one, or split the account.

## Rules

- Add a tool only when a real job needs it, after the job works by hand.
- Every new tool gets a column in the register above, with each agent's level, before first use.
- A tool used by a skill is named in that skill's steps.
- Connect the fewest apps that do the job. `mcps.md` has the order to add them in.

---

# Part two: choosing your platforms

This kit works with any AI assistant that can (a) follow pasted instructions and (b) read and write files in a shared folder. Some can also run on a schedule; that is what makes skills like the morning brief automatic.

_Checked 23 Nov 2026. These products change monthly. Before you pay, check the current plan page yourself._

## The short version

- **Already paying for one?** Start there. A kit you actually use in one tool beats a perfect stack you never set up.
- **Simplest start:** one tool, two agents (Chief of Staff and the Executor) as two projects or two custom assistants.
- **Mostly on your phone?** Pick a tool that messages you first and chats back: Grok Bot, Muse or Gemini.
- **Want things to happen while you sleep?** You need scheduled tasks (Claude, ChatGPT, Gemini, Grok Bot and Muse all have some form).
- **Match the tool to the job, not the brand.** The agents you talk to on your phone suit a tool built for that. The Executor suits the tool you trust most for careful reasoning and long documents. The Research desk suits a tool that cites sources well.
- **Confidential work:** none of these consumer tools is an approved system for confidential or client records. Use them for your own life, study and admin only.


## What each tool is good and bad at

### Claude (Anthropic) · tested end to end in chats (`test-log.md`); scheduled tasks not yet

| Pros | Cons |
|---|---|
| Strong at careful reasoning, long documents and writing. A natural Executor. | Scheduled tasks and the agent workspace (Cowork) need a paid plan. |
| Projects keep instructions, files and project memory together, which maps neatly onto one agent per project. | Fewer "it just does it on its own" features than Grok Bot or Muse; you set things up deliberately. |
| Reads skills natively: a `skills/` folder of `SKILL.md` files. | Connectors to your apps need a little setup the first time. |
| Scheduled tasks run in the cloud even when your computer is asleep. Can be set to always ask before using a connected tool. | |

**Where the agent card goes:** a Project's instructions (one project per agent), or a scheduled task's instructions for skills that run on a timer.

### ChatGPT (OpenAI) · should work, not yet tested

| Pros | Cons |
|---|---|
| The most familiar app; many people already use it daily. | Scheduled tasks and agent mode are tied to paid tiers and their limits change often. |
| Projects, custom GPTs and scheduled tasks cover most kit roles. | Long agent sessions can drift from instructions; keep tasks small. |
| Agent mode (ChatGPT Work) handles multi step tasks across connected apps and files. | Memory can mix contexts between agents if you use one chat for everything. |

**Where the agent card goes:** a Project's instructions, or a custom GPT per agent.

### Gemini (Google) · should work, not yet tested end to end

| Pros | Cons |
|---|---|
| Lives inside Google: Gmail, Drive, Docs, Calendar. If your life runs on Google, setup is light. | Up to 10 active schedules at a time. |
| Deep Research is a strong Research desk and can work over your Drive and Gmail if you connect them. | Scheduled answers are prepared in advance, so fast changing information may be slightly out of date. |
| Gems save an agent as a reusable assistant. | Be careful what you connect: a Research desk does not need your whole inbox. |

**Where the agent card goes:** a Gem per agent; a scheduled action for skills on a timer. A Gem can read your Drive but cannot write or move files: it gives you the file text to save, or leaves file moves to the Executor.

### Grok Bot (xAI) · tested end to end in grok.com chats (`test-log.md`); Bots and routines not yet

| Pros | Cons |
|---|---|
| Built for a team of named agents. Each Bot has a role and memory, and keeps working on a cloud computer while your laptop is closed. | Paid only: included with the X Subscription from its Premium tier upward. |
| Routines run on a schedule or when something happens; up to 50 per Bot. | Usage is a weekly allowance, so heavy weeks can be hard to predict. |
| Messages you first and chats back on your phone. Can work on websites that have no proper connection. | All your Bots share one computer and its logins. A separate Bot is **not** a security wall. |
| You set approvals per action: allow once, always, or deny. | You cannot choose the underlying model, and the product is still changing fast. |

**Where the agent card goes:** each Bot's role instructions; routines for the schedule.

### Muse (Meta) · should work, not yet tested

| Pros | Cons |
|---|---|
| Free to start (with a usage limit). On phone, desktop, Mac and inside WhatsApp: the easiest start if you are not technical. | Newer (launched Sept 2026); fewer people have tested it in a structured setup like this. |
| Proactive: it builds a plan, works in the background and comes back with suggestions. | Works best on your own device's files; sharing one folder with other tools needs more thought. |
| Asks before important actions (sending email, buying), with allow once, always or deny. | It is built to take actions; be strict about approvals from day one. |
| Runs on its own secure virtual computer, with your data stored separately. | Check what you share with Meta, and switch off training on your data if you prefer. |

**Where the agent card goes:** start a chat with the card as the first message and ask Muse to keep it as standing instructions; set permissions before connecting anything.

### Also worth knowing

- **Perplexity** (not yet tested). Answers with sources you can click and check: a natural Research desk. Not built to run your day or your files.
- **Microsoft Copilot** (not yet tested). Worth a look if your work or family already runs on Microsoft 365 (Outlook, OneDrive, Teams). Check current plans before choosing.
- **A local, offline model** (not yet tested; run on your own computer with LM Studio or Ollama). The most private option and free per month, but needs a capable laptop, more setup, and usually cannot run schedules or reach your calendar. Good for sensitive drafting later: you paste in only what you choose, and it has no access to the shared folder.

## Rules that do not change with the tool

- Every agent reads `AGENTS.md` first, and keeps to `security.md`.
- One writer per system. Only the Executor edits `memory.md`, `context/` and `skills/`.
- Agents draft, you approve, agents act.
- No confidential, client, money or password details anywhere in the folder, in any tool.

## Sources (checked 23 Nov 2026)

1. Anthropic Help Center: Schedule recurring tasks in Claude Cowork. https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork
2. Google Gemini Help: Schedules in Gemini Apps. https://support.google.com/gemini/answer/16316416
3. Google blog: Gemini Deep Research can connect to Gmail, Docs and Drive. https://blog.google/products-and-platforms/products/gemini/deep-research-workspace-app-integration/
4. Lindy: Grok Bot explained (pricing, routines, shared computer, approvals). https://www.lindy.ai/blog/grok-bot
5. Meta Newsroom: Introducing Muse. https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/
6. Meta AI: Muse features. https://ai.meta.com/muse/
7. OpenAI Help Center: ChatGPT agent. https://help.openai.com/en/articles/11752874-chatgpt-agent
8. Composio: ChatGPT agent mode explained (ChatGPT Work, limits). https://composio.dev/content/chatgpt-agent-mode-explained-what-it-can-and-cannot-do

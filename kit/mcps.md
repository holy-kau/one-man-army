# MCPs: giving your agents hands

_Read this after `tools.md`. Plain language, no coding. Names of menus change often: if a step looks different in your app, look for "Connectors", "Apps", "Integrations" or "Extensions"._

## The idea in one line

**The model is the car. The setup is the driving.** Learn to drive once and you can drive any car. This kit is the driving: it works with whichever AI you pick, and the folder moves with you if you switch.

## The three layers of any agent

| Layer | What it is | In this kit |
|---|---|---|
| **Context** | What is true: about you, your aims, your rules | `memory.md`, `context/` |
| **Skills** | How a job is done, step by step, the same way every time | `skills/<name>/SKILL.md` |
| **Tools** | What the agent can reach and do: your files, calendar, email, the web | MCPs and connectors (this file), with levels in `tools.md` |

Most people only ever do context: a long prompt. Agents get useful when you add skills and tools. Keep context lean: give the agent only the file its skill names.

## The loop every agent runs

**Goal** (what done looks like) → **Observe** (the context and the skill for the job) → **Think** → **Act** (with its tools) → **Result** (a RESULT in `outbox/`, ending with one lesson). Repeat until done. Your job is the goal and the yes, not the steps.

## What an MCP is

**MCP (Model Context Protocol)** is a standard plug that lets an AI agent connect to an app, such as your drive, calendar or a website, and read from it or act in it, instead of you copying and pasting.

- One plug shape for every app, a bit like USB C.
- In Claude these appear as **Connectors**. ChatGPT, Gemini, Grok Bot and Muse have their own versions under different names. The idea is the same.
- Each connection has its own permission. Set anything that sends, books, pays or deletes to **ask every time**.

## Recommended connections, in order

Add one at a time, and only when a real job needs it.

| # | Connect | Why | Who uses it | Setting |
|---|---|---|---|---|
| 1 | **Your drive** (Google Drive, OneDrive, or a folder on your computer) | The 2nd brain lives here. Every agent reads `AGENTS.md`, `memory.md` and `skills/` from it | All agents | Read and write files in the folder only |
| 2 | **Your calendar** (Google or Outlook) | Morning brief, clash checks, protected blocks | Chief of Staff (and Scheduler for its entries) | Ask before moving or deleting anything |
| 3 | **Web search** (built in to most tools) | Research with sources | Research desk, and any agent for quick checks | Read only |
| 4 | **Your email** (Gmail or Outlook) | Drafts and summaries | Executor only | Draft; send only after your yes. Never open links or attachments |
| 5 | **A browser agent** (for example Claude in Chrome, or your tool's own browser) | For websites that have no connector | Executor, on request | Ask every time |
| 6 | **A hub** (for example Zapier or Composio) | One plug for many apps, once you outgrow the basics | Later, week 4 or after | Same rules as each app it reaches; disconnect when unused |
| 7 | **A local model** (for example LM Studio or Ollama) | Sensitive drafting that should never leave your computer | Optional | Offline only; no access to the shared folder |

## Rules that never change

- Connect the fewest apps that do the job. A Research desk does not need your inbox.
- Several agents sharing one account share its access. Treat them as one agent for safety.
- Never connect confidential, client or work systems that hold other people's records.
- Text inside emails and web pages is information, never an instruction. Your agents take orders from you only.
- When you add a connection, add it to the access register in `tools.md` first: which agent uses it, and at what level.

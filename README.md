# One Man Army

A starter kit for running your life with a few AI agents and great skills. One shared folder, one charter, a Chief of Staff, an Executor, a few specialists, one shared library of skills, and a weekly rhythm. Agents draft, you approve, agents act.

**Try it:** [kaushikilango.com/tools/one-man-army](https://kaushikilango.com/tools/one-man-army/). The setup page asks ten questions and builds your kit as one zip: the kit filled in with your answers, `START-HERE.md`, and one short install note per AI tool. Paste the note, then ask for the morning brief. Or copy `kit/` by hand and follow `kit/README.md`.

Tested end to end on Claude and Grok, in chats (see `kit/test-log.md`). Scheduled runs, Grok Bots and Gemini are not yet tested end to end. Other tools should work, not yet tested.

## What's here

| Path | What it is |
|---|---|
| `kit/` | The kit itself: the charter (`AGENTS.md`), context, the skills library, tools and access, security, the rhythm (`HOW-WE-WORK.md`), agent cards. Start with `kit/README.md`. |
| `kit/test-log.md` | The end to end runs behind every "tested" claim. |
| `primer/primer.template.html` | The setup page, with the kit injected at build time. |
| `primer/build.py` | Builds the setup page on its own from the kit. |
| `web/` | The landing page, handbook, changelog and privacy pages, and `llms.txt`. |
| `CHANGELOG.md` | What changed in each version. |

## Build the setup page

```bash
python3 primer/build.py kit primer/primer.template.html dist/index.html
```

Open `dist/index.html` in a browser. No server, no dependencies. `web/build.py` builds the whole site; it also needs page assets that are not in this repo.

## Principles

- Few agents, great skills: every job lives once, as a skill.
- Goal, observe, think, act, result: one loop for every agent.
- Context says what is true, skills say how, tools say what may be touched.
- Agents draft, you approve, agents act. Nothing sends, pays, books, posts or deletes without your yes.
- The folder is the asset. The tools are replaceable.
- No patient, client, money or password details anywhere in the folder.

Not a medical device, not professional advice.

## Licence

MIT. Use it, fork it, make it yours.

# One Man Army · starter kit v3.2

_Own your AI agent team and your files. Agents draft, you approve, then agents act._

## Start here
1. Keep this folder somewhere you own and your AI can read (Google Drive, OneDrive, iCloud or your computer).
2. Paste `.oma/INSTALL-PROMPT.md` into your main AI and answer the five questions. Save the two files it writes into `user/`.
3. Say "run morning-brief".

Coming from v1 or v2: `.oma/UPGRADE-FROM-V2.md`.

## What is in this folder
| Path | What |
|---|---|
| `AGENTS.md` | Boot pointer for tools that read `AGENTS.md` |
| `.oma/KERNEL.md` | The only rulebook: the loop, the approval rails, token rules, model tiers |
| `.oma/skills/` | Seven core skills: morning-brief, inbox-triage, deep-work, calendar-keeper, weekly-review, safety-gate, interview-me |
| `.oma/INSTALL-PROMPT.md` | One paste, five questions |
| `.oma/UPGRADE-FROM-V2.md` | One paste to move an older kit to v3 |
| `.oma/scripts/oma-update.sh` | Safe updates; never touches `user/` |
| `user/profile.yaml`, `user/state.yaml` | Who you are and your rules; your goal, hours, dates and open items |
| `user/skills/`, `user/ref/` | Your own skills (copy `_template/`) and reference files |
| `inbox/`, `outbox/` | Tasks in (`_TEMPLATE.md`), results out; finished ones move to `done/` |
| `test-log.md` | Every "tested" claim points here |

## Rules
Nothing sends, pays, books, posts or deletes without your yes. No passwords, account numbers or money figures in any file. Delete nothing: move old files to `_archive/`.

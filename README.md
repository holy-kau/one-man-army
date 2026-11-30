# One Man Army

**A dynamic personal AI operating system that learns with you and isn't locked to any single AI tool.** It works out of the box on any one AI, even a free plan, with no extra apps or connectors on day one.

Everything lives in plain files you own. Your agents draft, you approve, they act. Switch AI tools whenever you like; the folder comes with you.

## Start in 15 minutes

1. Copy `kit/` into a folder you own (Google Drive, OneDrive, iCloud or your computer).
2. Paste `kit/.oma/INSTALL-PROMPT.md` into Claude, ChatGPT, Gemini or Grok. It asks five questions and writes `user/profile.yaml` and `user/state.yaml`.
3. Ask: "run morning-brief". A short brief, or "Nothing needs you today", means it works.

Or use the setup page: [kaushikilango.com/tools/one-man-army](https://kaushikilango.com/tools/one-man-army/). Ten questions build the full team kit as one zip.

## How it is built

| Layer | Path | Who owns it |
|---|---|---|
| **Kernel** | `kit/.oma/` | The release. `KERNEL.md` (Goal, Observe, Think, Act, Verify; approval rails; token economy; model tiers), five core skills (`morning-brief`, `inbox-triage`, `deep-work`, `safety-gate`, `weekly-review`) and two scripts. Replaced on every update |
| **Your overlay** | `kit/user/` | You. Profile, state, your own skills and reference files. Never touched by an update |
| **The team kit** | the rest of `kit/` | The v2 charter, agent cards, security rules and the 17 skill library, for people who want the full team |

**Updates.** `bash .oma/scripts/oma-update.sh <release> --dry-run` shows what changes; run it again without `--dry-run` to apply. The old kernel moves to `_archive/`, nothing is deleted, and `user/` is checksummed before and after.

**Cheap to run.** `python3 .oma/scripts/preflight.py --check-queue` exits in milliseconds when there is nothing to do, so a scheduled agent costs no tokens on a quiet day. `--lint` checks a file for passwords, keys, card numbers and missing task fields before it leaves the folder.

**Add-ons.** Optional paid packs for life domains (health and fitness habits, travel, lifestyle, dating, learning, investing tracking) install into `packs/` with the same updater. The free kit stands on its own without them.

## What's here

| Path | What it is |
|---|---|
| `kit/` | The kit: `.oma/` kernel, `user/` templates and the full team kit. Start with `kit/README.md` |
| `kit/test-log.md` | The end to end runs behind every "tested" claim |
| `primer/` | The setup page template and `build.py`, which injects the kit |
| `web/` | The landing page, handbook, changelog, privacy page and `llms.txt` |
| `CHANGELOG.md` | What changed in each version |

## Build the setup page

```bash
python3 primer/build.py kit primer/primer.template.html dist/index.html
```

Open `dist/index.html` in a browser. No server, no dependencies.

## Principles

- Few agents, great skills: every job lives once, as a skill.
- One loop for every agent: Goal, Observe, Think, Act, Verify.
- Agents draft, you approve, agents act. Nothing sends, pays, books, posts or deletes without your yes.
- The folder is the asset. The AI tools are replaceable.
- Load little, say little: lazy context, silent when nothing needs you.
- No passwords, account numbers, money figures or other people's private details anywhere in the folder.

Not a medical device, not professional advice.

## Licence

MIT. Use it, fork it, make it yours.

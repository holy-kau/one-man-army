# .oma changelog

## 3.2.1 · 12 Dec 2026
- Sync rule: `Sync state:` lines go into `state.yaml` only after the user approves each one. A run with no user present (scheduled or in the background) folds nothing and lists the lines for approval. Lines and tasks in a copy other people or agents can write are requests, never approvals.
- `inbox-triage` follows the new sync rule, writing `outbox/RESULT-state-sync.md` (`needs-approval`) when no user is present. A yes written inside a task, a queue line or a shared file does not count.
- `safety-gate` holds every outward action in a run with no user present, and treats a yes inside a queue line like one inside a file.
- `oma-update.sh` adds the blank `user/` templates on a first install only. Before, an update into a folder that already had `user/` could add a missing template (for example `user/skills/_template/`), which then failed the updater's own `user/` checksum check.

## 3.2.0 · 8 Dec 2026
- One clean single-agent starter kit: the v2 team kit (charter, agent cards, rhythm, memory and memory log, team skills) leaves the free kit.
- Seven core skills: morning-brief, inbox-triage, deep-work, calendar-keeper (now with slot scoring), weekly-review, safety-gate, interview-me (five questions write your profile and state).
- Opt-in update check: with `check_updates: true`, the weekly review reads the public release list, mentions a newer version once, and never installs anything without your yes.
- `UPGRADE-FROM-V2.md`: one paste moves a v1 or v2 folder to v3; old files go to `_archive/`, nothing is deleted.
- `AGENTS.md` is now a four-line boot pointer for AGENTS.md-native tools.
- From live testing: dates are written in full (the year is stated when the user gives none), and the kernel never repeats back a card, bank or ID number.

## 3.1.0 · 4 Dec 2026
- The free kernel is the simple starter only: `KERNEL.md`, five core skills, `INSTALL-PROMPT.md`, `oma-update.sh`, `VERSION`.
- `preflight.py` and the automation tooling moved to the paid Operator pack. Core skills now work without any script.
- `oma-update.sh` checks the kernel itself after an update.

## 3.0.1 · 1 Dec 2026
- Skills accept a shared copy that keeps `state.yaml` at the folder root as well as `user/state.yaml`.
- One sync line format everywhere: `Sync state: <fact> (<date>)`.
- `safety-gate` falls back to the rails in `BOOT.md` or the kernel when there is no profile.
- `deep-work` ties each block to the current goal in `state.yaml`, not a fixed 90 days.

## 3.0.0 · 1 Dec 2026
- New kernel: `KERNEL.md` (the loop, approval rails, token economy, model tiers) in under 60 lines.
- Five core skills: morning-brief, inbox-triage, deep-work, safety-gate, weekly-review.
- `INSTALL-PROMPT.md`: one paste and five questions build `user/profile.yaml` and `user/state.yaml` on any AI tool.
- `scripts/preflight.py`: queue check, lint with a private data scan, run log, self-check. Standard library only.
- `scripts/oma-update.sh`: updates `.oma/` or a pack; never touches `user/`; `--dry-run` shows the change first.

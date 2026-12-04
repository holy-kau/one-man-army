# .oma changelog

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

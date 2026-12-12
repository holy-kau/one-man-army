#!/usr/bin/env bash
# One Man Army updater. Replaces .oma/ (or one pack under packs/) from a release. Never touches user/.
#
#   oma-update.sh <source> [--target DIR] [--dry-run]
#   oma-update.sh --pack <pack-dir> [--target DIR] [--dry-run]
#   oma-update.sh --tag <vX.Y.Z> --repo <git-repo> [--target DIR] [--dry-run]
#
# <source>  a release folder: either a kit folder holding .oma/, or the .oma/ folder itself.
# --pack    a pack folder holding pack.yaml and skills/. Installed to packs/<name>/.
# --tag     take .oma/ from kit/.oma at that tag in a local git repo (git archive; no network).
# Nothing is deleted: the old copy moves to _archive/ first. user/ is checksummed before and after.
set -euo pipefail

TARGET="$PWD"; SRC=""; PACK=""; TAG=""; REPO=""; DRY=0
while [ $# -gt 0 ]; do
  case "$1" in
    --target) TARGET="$2"; shift 2 ;;
    --dry-run) DRY=1; shift ;;
    --pack) PACK="$2"; shift 2 ;;
    --tag) TAG="$2"; shift 2 ;;
    --repo) REPO="$2"; shift 2 ;;
    -h|--help) sed -n '2,13p' "$0"; exit 0 ;;
    *) SRC="$1"; shift ;;
  esac
done
TARGET="$(cd "$TARGET" && pwd)"
TS="$(date +%Y%m%d-%H%M%S)"
say() { printf '%s\n' "$*"; }
sum_user() { if [ -d "$TARGET/user" ]; then (cd "$TARGET" && find user -type f ! -name .DS_Store -print0 | sort -z | xargs -0 shasum -a 256 | shasum -a 256 | cut -c1-16); else echo none; fi; }

BEFORE="$(sum_user)"
TMP=""
cleanup() { [ -n "$TMP" ] && [ -d "$TMP" ] && mv "$TMP" "${TMPDIR:-/tmp}/oma-update-spent-$TS" 2>/dev/null || true; }
trap cleanup EXIT

if [ -n "$PACK" ]; then
  [ -f "$PACK/pack.yaml" ] || { say "error: $PACK has no pack.yaml"; exit 2; }
  NAME="$(sed -n 's/^name:[[:space:]]*//p' "$PACK/pack.yaml" | head -1 | tr -d '"'"'"' ')"
  NEEDS="$(sed -n 's/^requires_oma:[[:space:]]*//p' "$PACK/pack.yaml" | head -1 | tr -d '"'"'"' ')"
  HAVE="$(cat "$TARGET/.oma/VERSION" 2>/dev/null || echo none)"
  [ -n "$NAME" ] || { say "error: pack.yaml has no name"; exit 2; }
  NEEDMAJ="$(printf '%s' "${NEEDS#>=}" | cut -d. -f1)"
  if [ -n "$NEEDS" ] && [ "${HAVE%%.*}" != "$NEEDMAJ" ]; then
    say "error: pack needs .oma $NEEDS, this folder has $HAVE"; exit 3
  fi
  DEST="$TARGET/packs/$NAME"
  say "pack: $NAME -> packs/$NAME (kernel $HAVE)"
  if [ "$DRY" = 1 ]; then
    say "dry run: would install these files:"; (cd "$PACK" && find . -type f ! -name .DS_Store ! -path './tests/*' ! -path './.git/*' | sort | sed 's|^\./|  |')
    say "user/ checksum: $BEFORE (unchanged, nothing written)"; exit 0
  fi
  if [ -d "$DEST" ]; then mkdir -p "$TARGET/_archive"; mv "$DEST" "$TARGET/_archive/pack-$NAME-$TS"; say "old pack moved to _archive/pack-$NAME-$TS"; fi
  mkdir -p "$DEST"
  (cd "$PACK" && find . -type f ! -name .DS_Store ! -path './tests/*' ! -path './.git/*' -print0 | while IFS= read -r -d '' f; do mkdir -p "$DEST/$(dirname "$f")"; cp -p "$f" "$DEST/$f"; done)
else
  if [ -n "$TAG" ]; then
    [ -n "$REPO" ] || { say "error: --tag needs --repo"; exit 2; }
    TMP="$(mktemp -d)"; git -C "$REPO" archive "$TAG" kit/.oma kit/user | tar -x -C "$TMP"; SRC="$TMP/kit"
  fi
  [ -n "$SRC" ] || { say "error: give a release folder, --tag or --pack"; exit 2; }
  if [ -f "$SRC/.oma/KERNEL.md" ]; then NEW="$SRC/.oma"; elif [ -f "$SRC/KERNEL.md" ]; then NEW="$SRC"; else say "error: no KERNEL.md in $SRC"; exit 2; fi
  NEWV="$(cat "$NEW/VERSION")"; OLDV="$(cat "$TARGET/.oma/VERSION" 2>/dev/null || echo none)"
  say ".oma: $OLDV -> $NEWV"
  if [ "$DRY" = 1 ]; then
    say "dry run: changes .oma/ would get:"
    if [ -d "$TARGET/.oma" ]; then D="$(diff -rq -x .DS_Store "$TARGET/.oma" "$NEW" || true)"; if [ -n "$D" ]; then printf '%s\n' "$D" | sed 's/^/  /'; else say "  no changes"; fi; else (cd "$NEW" && find . -type f | sort | sed 's|^\./|  new |'); fi
  else
    if [ -d "$TARGET/.oma" ]; then mkdir -p "$TARGET/_archive"; mv "$TARGET/.oma" "$TARGET/_archive/oma-$OLDV-$TS"; say "old kernel moved to _archive/oma-$OLDV-$TS"; fi
    mkdir -p "$TARGET/.oma"; cp -Rp "$NEW/." "$TARGET/.oma/"
    # First install only (no user/ folder yet): blank user templates. An update never adds to user/.
    if [ "$BEFORE" = none ] && [ -d "$NEW/../user" ]; then
      (cd "$NEW/../user" && find . -type f ! -name .DS_Store -print0 | while IFS= read -r -d '' f; do
        [ -e "$TARGET/user/$f" ] || { mkdir -p "$TARGET/user/$(dirname "$f")"; cp -p "$f" "$TARGET/user/$f"; say "  new user/${f#./}"; }; done)
    fi
    mkdir -p "$TARGET/inbox" "$TARGET/logs"; [ -e "$TARGET/inbox/QUEUE.md" ] || printf '# QUEUE\n\n' > "$TARGET/inbox/QUEUE.md"
  fi
  if [ -f "$NEW/CHANGELOG.md" ]; then say "changelog:"; awk '/^## /{n++} n==1' "$NEW/CHANGELOG.md" | sed 's/^/  /'; fi
fi

if [ "$DRY" = 0 ]; then
  for f in KERNEL.md VERSION skills; do [ -e "$TARGET/.oma/$f" ] || { say "self-check: .oma/$f missing"; exit 5; }; done; say "self-check: ok (v$(cat "$TARGET/.oma/VERSION"))"
fi
AFTER="$(sum_user)"
if [ "$BEFORE" = "$AFTER" ] || [ "$BEFORE" = none ]; then say "user/ checksum: $AFTER (untouched)"; else say "error: user/ changed ($BEFORE -> $AFTER)"; exit 4; fi

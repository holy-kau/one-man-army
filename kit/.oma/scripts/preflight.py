#!/usr/bin/env python3
"""One Man Army preflight: Tier 0 checks that cost no model tokens. Python 3 standard library only.

  preflight.py --check-queue           exit 0 and print nothing if inbox/QUEUE.md and inbox/TASK-*.md hold no work;
                                       exit 10 and print the count if there is work.
  preflight.py --lint FILE [FILE ...]  task fields (TASK-*.md: goal, done looks like, off limits) and a private data scan.
                                       exit 0 clean, exit 1 with one line per finding.
  preflight.py --log-run SKILL STATUS [NOTE]   append one JSON line to logs/runs.jsonl.
  preflight.py --self-check            check the kernel layout. exit 0 if sound.
  --root DIR                           the One Man Army folder (default: nearest folder above here holding .oma/).
"""
import sys, os

if "--check-queue" in sys.argv:
    # Fast path: only os and sys, so an empty queue exits in milliseconds and costs no model tokens.
    if "--root" in sys.argv:
        _root = os.path.expanduser(sys.argv[sys.argv.index("--root") + 1])
    else:
        _root = os.getcwd()
        for _start in (os.getcwd(), os.path.dirname(os.path.abspath(__file__))):
            _d = _start
            while True:
                if os.path.exists(os.path.join(_d, ".oma", "KERNEL.md")):
                    _root = _d; break
                if os.path.dirname(_d) == _d:
                    break
                _d = os.path.dirname(_d)
            if _root != os.getcwd() or os.path.exists(os.path.join(_root, ".oma", "KERNEL.md")):
                break
    _n, _q = 0, os.path.join(_root, "inbox", "QUEUE.md")
    if os.path.exists(_q):
        with open(_q, encoding="utf-8") as _fh:
            for _ln in _fh:
                _s = _ln.strip()
                if _s and not _s.startswith(("#", "_", ">", "<!--")) and _s not in ("-", "*"):
                    _n += 1
    _ib = os.path.join(_root, "inbox")
    if os.path.isdir(_ib):
        _n += sum(1 for f in os.listdir(_ib) if f.startswith("TASK-") and f.endswith(".md"))
    if _n:
        print(f"queue: {_n} item(s)")
    sys.exit(10 if _n else 0)

import argparse, datetime, json, pathlib, re

SECRETS = [
    ("card number", re.compile(r"\b(?:\d[ -]?){13,19}\b")),
    ("API key", re.compile(r"\b(?:sk-[A-Za-z0-9_-]{16,}|sk-ant-[A-Za-z0-9_-]{16,}|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{30,}|xox[abpr]-[A-Za-z0-9-]{10,}|AIza[0-9A-Za-z_-]{30,})")),
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("password", re.compile(r"(?i)\b(?:password|passwd|pwd)\s*[:=]\s*\S+")),
    ("national ID", re.compile(r"\b[STFGM]\d{7}[A-Z]\b")),
    ("IBAN", re.compile(r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b")),
    ("money figure", re.compile(r"(?i)(?:S\$|US\$|\$|£|€|SGD|USD)\s?\d[\d,]*(?:\.\d+)?\s*(?:k|m)?\b(?!\s*(?:/|per)\s*(?:month|mo|hr|hour)\b)")),
]
TASK_FIELDS = [("goal", r"(?im)^\W*(?:#+\s*)?goal\b"), ("done looks like", r"(?im)done looks like"), ("off limits", r"(?im)off limits")]


def luhn(digits):
    s, alt = 0, False
    for ch in reversed(digits):
        d = int(ch)
        if alt:
            d = d * 2 - 9 if d > 4 else d * 2
        s, alt = s + d, not alt
    return s % 10 == 0


def find_root(arg):
    if arg:
        return pathlib.Path(arg).expanduser().resolve()
    here = pathlib.Path(__file__).resolve()
    for p in [pathlib.Path.cwd(), *pathlib.Path.cwd().parents, *here.parents]:
        if (p / ".oma" / "KERNEL.md").exists():
            return p
    return pathlib.Path.cwd()


def check_queue(root):
    n = 0
    q = root / "inbox" / "QUEUE.md"
    if q.exists():
        for ln in q.read_text(encoding="utf-8").splitlines():
            s = ln.strip()
            if s and not s.startswith(("#", "_", ">", "<!--")) and s not in ("-", "*"):
                n += 1
    n += len([p for p in (root / "inbox").glob("TASK-*.md")]) if (root / "inbox").exists() else 0
    if n:
        print(f"queue: {n} item(s)")
        return 10
    return 0


def lint(files, money_ok=False):
    bad = 0
    for f in files:
        p = pathlib.Path(f)
        if not p.exists():
            print(f"{f}: missing"); bad += 1; continue
        text = p.read_text(encoding="utf-8", errors="replace")
        if p.name.startswith("TASK-") and p.name != "TASK-_TEMPLATE.md":
            for label, rx in TASK_FIELDS:
                if not re.search(rx, text):
                    print(f"{f}: task field missing: {label}"); bad += 1
        for i, line in enumerate(text.splitlines(), 1):
            for label, rx in SECRETS:
                if label == "money figure" and money_ok:
                    continue
                for m in rx.finditer(line):
                    if label == "card number":
                        digits = re.sub(r"\D", "", m.group(0))
                        if not (13 <= len(digits) <= 19 and luhn(digits)):
                            continue
                    print(f"{f}:{i}: possible {label}"); bad += 1
    return 1 if bad else 0


def log_run(root, skill, status, note):
    logs = root / "logs"
    logs.mkdir(exist_ok=True)
    ver = (root / ".oma" / "VERSION").read_text().strip() if (root / ".oma" / "VERSION").exists() else "unknown"
    row = {"ts": datetime.datetime.now().astimezone().isoformat(timespec="seconds"), "skill": skill,
           "status": status, "note": note, "oma": ver}
    with open(logs / "runs.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    return 0


def self_check(root):
    oma, errs = root / ".oma", []
    ver = (oma / "VERSION").read_text().strip() if (oma / "VERSION").exists() else ""
    if not re.fullmatch(r"\d+\.\d+\.\d+", ver):
        errs.append("VERSION is not MAJOR.MINOR.PATCH")
    k = oma / "KERNEL.md"
    if not k.exists():
        errs.append("KERNEL.md missing")
    else:
        lines = k.read_text(encoding="utf-8").splitlines()
        if len(lines) >= 60:
            errs.append(f"KERNEL.md has {len(lines)} lines (limit 59)")
        if round(len(" ".join(lines).split()) * 1.33) >= 900:
            errs.append("KERNEL.md over 900 tokens")
    skills = sorted((oma / "skills").glob("*/SKILL.md"))
    for s in skills:
        t = s.read_text(encoding="utf-8")
        fm = re.match(r"---\n(.*?)\n---", t, re.S)
        if not fm or not re.search(r"^name:\s*\S", fm.group(1), re.M) or not re.search(r"^description:\s*\S", fm.group(1), re.M):
            errs.append(f"{s.parent.name}: frontmatter needs name and description")
        if len(t.splitlines()) >= 60:
            errs.append(f"{s.parent.name}: {len(t.splitlines())} lines (limit 59)")
    if len(skills) < 5:
        errs.append(f"only {len(skills)} core skills")
    for e in errs:
        print("self-check:", e)
    if not errs:
        print(f"self-check: ok (v{ver}, {len(skills)} core skills)")
    return 1 if errs else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check-queue", action="store_true")
    g.add_argument("--lint", nargs="+", metavar="FILE")
    g.add_argument("--log-run", nargs="+", metavar=("SKILL", "STATUS"))
    g.add_argument("--self-check", action="store_true")
    ap.add_argument("--allow-money", action="store_true", help="skip the money figure check (for pricing pages)")
    a = ap.parse_args()
    root = find_root(a.root)
    if a.check_queue:
        return check_queue(root)
    if a.lint:
        return lint(a.lint, a.allow_money)
    if a.log_run:
        if len(a.log_run) < 2:
            ap.error("--log-run needs SKILL and STATUS")
        return log_run(root, a.log_run[0], a.log_run[1], " ".join(a.log_run[2:]))
    return self_check(root)


if __name__ == "__main__":
    sys.exit(main())

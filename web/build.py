"""Build the One Man Army site.

  python3 web/build.py            builds web/dist, a copy of the site root: dist/tools/one-man-army/ plus dist/fonts
                                  (fonts only so the checks see real paths; they are never synced)
  python3 web/build.py --sync     builds, then copies dist/tools/one-man-army/ into the live site folder
                                  (~/HQ/Projects/kaushikilango-site/site/tools/one-man-army/). Nothing else in site/ changes.

The page uses files from the taste skill (design-taste-frontend); only the ones it needs are copied in, at build time
(TASTE_SKILL, below). Writes the whole /tools/one-man-army/ tree:
  index.html            the landing page (web/landing.html)
  start/index.html      the six step setup page (primer/primer.template.html with every kit file injected)
  handbook/ changelog/ privacy/   pages rendered from Markdown into web/page.template.html
  llms.txt              the agent entry point (web/llms.txt, with agent and skill links filled in)
  kit/**.md             the raw kit files, lane and skill markers removed
  assets/               web/assets, copied as is
No dependencies beyond the standard library.
"""
import datetime, html, json, os, pathlib, re, shutil, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
KIT, WEB = ROOT / "kit", ROOT / "web"
SITE = pathlib.Path.home() / "HQ/Projects/kaushikilango-site/site"
TASTE = pathlib.Path.home() / "HQ/Projects/kaushikilango-site/.claude/skills/design-taste-frontend/assets"
FRAGMENTS = ["code", "window", "doc", "checklist", "notify", "chat", "search", "stat", "toggles"]
TASTE_FILES = (["system.css", "system.js", "motion/motion.css", "motion/motion.js", "layout/layout.css", "layout/layout.js",
                "icons/icon.css", "ui/base.css", "ui/cards.css", "ui/ui.js", "ui/icons/md.svg", "moments/moments.js", "moments/lib.js",
                "moments/iris-opens/moment.js", "moments/iris-opens/moment.css", "moments/iris-opens/meta.json"]
               + [f"ui/{n}/{f}" for n in FRAGMENTS for f in ("fragment.css", "fragment.js", "meta.json")])
BASE = "https://kaushikilango.com/tools/one-man-army/"
REPO = "https://github.com/holy-kau/one-man-army"
# Level 3 "Talk to us" address. Unset: the page says the contact link is coming soon (no address is invented).
CONTACT_EMAIL = os.environ.get("OMA_CONTACT_EMAIL", "").strip()
MARK = re.compile(r"<!--(lane|skill):[\w|-]+-->")


def kit_files():
    return {p.relative_to(KIT).as_posix(): p.read_text(encoding="utf-8") for p in sorted(KIT.rglob("*.md"))}


# ---------- a small Markdown renderer: headings, paragraphs, lists, tables, code, quotes, inline marks ----------
def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def inline(t):
    codes = []
    t = re.sub(r"`([^`]+)`", lambda m: codes.append(m.group(1)) or f"\0{len(codes)-1}\0", t)
    t = html.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+|[./#][^)\s]*)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])_(.+?)_(?!\w)", r"<em>\1</em>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)", r"<em>\1</em>", t)
    return re.sub(r"\0(\d+)\0", lambda m: "<code>" + html.escape(codes[int(m.group(1))]) + "</code>", t)


def md(text, prefix="", toc=None, shift=0):
    lines = MARK.sub("", re.sub(r"<!--.*?-->", "", text, flags=re.S)).split("\n")
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1; continue
        if ln.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"): j += 1
            out.append("<pre><code>" + html.escape("\n".join(lines[i+1:j])) + "</code></pre>"); i = j + 1; continue
        m = re.match(r"(#{1,6})\s+(.*)", ln)
        if m:
            lvl = min(6, len(m.group(1)) + shift); txt = m.group(2).strip(); hid = prefix + slug(txt)
            if toc is not None and lvl == 2 + shift: toc.append((hid, re.sub(r"[`*_]", "", txt)))
            out.append(f'<h{lvl} id="{hid}">{inline(txt)}</h{lvl}>'); i += 1; continue
        if ln.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|\s*$", lines[i+1]):
            row = lambda r: [c.strip() for c in r.strip().strip("|").split("|")]
            head = row(ln); body = []; j = i + 2
            while j < len(lines) and lines[j].startswith("|"): body.append(row(lines[j])); j += 1
            out.append('<div class="table"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body) + "</tbody></table></div>")
            i = j; continue
        if re.match(r"\s*([-*]|\d+\.)\s", ln):
            tag = "ol" if re.match(r"\s*\d+\.", ln) else "ul"; items = []; j = i
            while j < len(lines) and (re.match(r"\s*([-*]|\d+\.)\s", lines[j]) or (lines[j].startswith("  ") and lines[j].strip())):
                if re.match(r"\s*([-*]|\d+\.)\s", lines[j]): items.append(re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[j]))
                else: items[-1] += " " + lines[j].strip()
                j += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>"); i = j; continue
        if ln.startswith(">"):
            j = i; q = []
            while j < len(lines) and lines[j].startswith(">"): q.append(lines[j].lstrip("> ")); j += 1
            out.append("<blockquote><p>" + inline(" ".join(q)) + "</p></blockquote>"); i = j; continue
        if re.match(r"^-{3,}\s*$", ln):
            out.append("<hr>"); i += 1; continue
        j = i; para = []
        while j < len(lines) and lines[j].strip() and not re.match(r"(#{1,6}\s|```|\||>|\s*([-*]|\d+\.)\s|-{3,}\s*$)", lines[j]):
            para.append(lines[j].strip()); j += 1
        out.append("<p>" + inline(" ".join(para)) + "</p>"); i = j
    return "\n".join(out)


def page(tpl, title, desc, body, depth):
    up = "../" * depth
    return (tpl.replace("/*TITLE*/", html.escape(title)).replace("/*DESC*/", html.escape(desc))
               .replace("/*BODY*/", body).replace("/*UP*/", up))


def main(root, sync=False):
    root = pathlib.Path(root); files = kit_files()
    if root.exists(): shutil.rmtree(root)
    out = root / "tools/one-man-army"; out.mkdir(parents=True)
    if (SITE / "fonts").exists(): shutil.copytree(SITE / "fonts", root / "fonts")

    ver = (KIT / ".oma/VERSION").read_text(encoding="utf-8").strip()
    zip_name = f"one-man-army-v{ver}.zip"
    contact = (f'<a class="link" href="mailto:{html.escape(CONTACT_EMAIL)}?subject=Founding%20Corporate%20Deployment">Talk to us</a>'
               if CONTACT_EMAIL else '<span class="muted">Talk to us: contact link coming soon.</span>')

    # landing page and assets
    if (WEB / "landing.html").exists():
        land = (WEB / "landing.html").read_text(encoding="utf-8")
        land = land.replace("/*VERSION*/", ver).replace("/*ZIP*/", zip_name).replace("/*REPO*/", REPO).replace("/*CONTACT*/", contact)
        (out / "index.html").write_text(land, encoding="utf-8")
    if (WEB / "favicon.svg").exists(): shutil.copy(WEB / "favicon.svg", out / "favicon.svg")
    for f in TASTE_FILES:
        src = TASTE / f
        if not src.exists(): sys.exit(f"missing taste skill file: {src}")
        (out / "assets" / f).parent.mkdir(parents=True, exist_ok=True); shutil.copy(src, out / "assets" / f)
    if (WEB / "assets").exists(): shutil.copytree(WEB / "assets", out / "assets", dirs_exist_ok=True)

    # raw kit for agents
    for p, t in files.items():
        f = out / "kit" / p; f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(MARK.sub("", t), encoding="utf-8")

    # the kit as one zip (every file, scripts included), and the public release list the opt-in update check reads
    with zipfile.ZipFile(out / zip_name, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(KIT.rglob("*")):
            if f.is_file() and f.name != ".DS_Store":
                z.write(f, "one-man-army/" + f.relative_to(KIT).as_posix())
    notes = re.search(rf"^## v{re.escape(ver)}.*?\n(.*?)(?=^## |\Z)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M | re.S)
    summary = " ".join(re.sub(r"[*`]", "", l.lstrip("- ")).strip() for l in (notes.group(1) if notes else "").splitlines() if l.startswith("- "))
    (out / "releases.json").write_text(json.dumps({
        "latest_kernel": ver, "released": datetime.date.today().isoformat(), "changelog": summary,
        "github_release_url": f"{REPO}/releases/tag/v{ver}", "download": BASE + zip_name,
        "packs": [], "note": "Static file. Agents read it only when check_updates is true; nothing is installed without the user's yes."
    }, indent=2) + "\n", encoding="utf-8")

    # llms.txt
    agents = []
    skills = [p for p in files if re.match(r"\.oma/skills/[^/]+/SKILL\.md$", p)]
    desc = lambda t: (re.search(r"^description:\s*(.+)$", t, re.M) or re.search(r"^_?(.+?)_?$", t, re.M)).group(1).strip()
    first = lambda t: re.sub(r"^#\s*", "", t.strip().split("\n")[0])
    llms = (WEB / "llms.txt").read_text(encoding="utf-8")
    llms = llms.replace("/*AGENT_LINKS*/", "\n".join(f"- [{first(files[p])}]({BASE}kit/{p})" for p in agents))
    llms = llms.replace("/*SKILL_LINKS*/", "\n".join(f"- [{p.split('/')[2]}]({BASE}kit/{p}): {desc(files[p])}" for p in skills)).replace("/*ZIP*/", BASE + zip_name)
    (out / "llms.txt").write_text(llms, encoding="utf-8")

    # Markdown pages
    tpl_path = WEB / "page.template.html"
    if tpl_path.exists():
        tpl = tpl_path.read_text(encoding="utf-8")
        toc, parts = [], []
        for name in ["README.md", "AGENTS.md", ".oma/KERNEL.md", ".oma/INSTALL-PROMPT.md", ".oma/UPGRADE-FROM-V2.md"]:
            parts.append(f'<section class="doc" id="{slug(name)}">' + md(files[name], prefix=slug(name) + "-", toc=None, shift=1)
                         .replace("<h2 ", "<h2 data-file=\"" + name + "\" ", 1) + "</section>")
            toc.append((slug(name), name))
        nav = '<nav class="toc" aria-label="Contents"><ol>' + "".join(f'<li><a href="#{h}">{html.escape(t)}</a></li>' for h, t in toc) + "</ol></nav>"
        hb = '<h1>Handbook</h1><p class="lead">The rules every agent in the kit follows, in full. Each section is a file in your kit.</p>' + nav + "".join(parts)
        (out / "handbook").mkdir(); (out / "handbook/index.html").write_text(page(tpl, "Handbook · One Man Army", "The rules every agent in the One Man Army kit follows.", hb, 1), encoding="utf-8")
        cl = md((ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))
        (out / "changelog").mkdir(); (out / "changelog/index.html").write_text(page(tpl, "Changelog · One Man Army", "Every change to the One Man Army kit, dated.", cl, 1), encoding="utf-8")
        pv = md((WEB / "privacy.md").read_text(encoding="utf-8"))
        (out / "privacy").mkdir(); (out / "privacy/index.html").write_text(page(tpl, "Privacy · One Man Army", "What the One Man Army pages collect: nothing.", pv, 1), encoding="utf-8")
        st = (WEB / "start.md").read_text(encoding="utf-8").replace("/*ZIP*/", zip_name).replace("/*REPO*/", REPO).replace("/*VERSION*/", ver)
        st = st.replace("/*INSTALL_PROMPT*/", files[".oma/INSTALL-PROMPT.md"].split("```", 2)[1].strip("\n") if "```" in files[".oma/INSTALL-PROMPT.md"] else "")
        (out / "start").mkdir(); (out / "start/index.html").write_text(page(tpl, "Set up One Man Army", "Set up the One Man Army starter kit in one sitting.", md(st), 1), encoding="utf-8")

    n = sum(1 for _ in out.rglob("*") if _.is_file())
    print(f"{len(files)} kit files, {n} files written -> {out}")
    if sync:
        dest = SITE / "tools/one-man-army"
        if not SITE.is_dir(): sys.exit(f"site folder not found: {SITE}")
        if dest.exists():  # never erase: the previous version moves to the archive
            arch = pathlib.Path.home() / "HQ/Archive" / f"site-sync-{datetime.datetime.now():%Y%m%d-%H%M%S}"
            arch.mkdir(parents=True); shutil.move(str(dest), str(arch / "one-man-army")); print(f"previous site -> {arch}")
        shutil.copytree(out, dest)
        print(f"synced -> {dest}")


if __name__ == "__main__":
    main(ROOT / "web/dist", sync="--sync" in sys.argv)

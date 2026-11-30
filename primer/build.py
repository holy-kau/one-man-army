"""Build the primer: inject every kit file into the page template as JSON."""
import json, pathlib, sys

kit = pathlib.Path(sys.argv[1])
tpl = pathlib.Path(sys.argv[2])
out = pathlib.Path(sys.argv[3])

# Markdown everywhere, plus the v3 kernel's scripts, VERSION and the user/ YAML templates.
KEEP = {".md", ".py", ".sh", ".yaml"}
files = {p.relative_to(kit).as_posix(): p.read_text(encoding="utf-8")
         for p in sorted(kit.rglob("*"))
         if p.is_file() and p.name != ".DS_Store" and (p.suffix in KEEP or p.name == "VERSION")}
blob = json.dumps(files, ensure_ascii=False).replace("</", "<\\/")
html = tpl.read_text(encoding="utf-8").replace("/*KIT_JSON*/", blob, 1)
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html, encoding="utf-8")
print(f"{len(files)} kit files, {len(html)//1024} KB -> {out}")

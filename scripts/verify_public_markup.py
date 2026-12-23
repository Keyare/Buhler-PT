"""Check relative Markdown destinations, protected math syntax, and SVG structure.
This is a source-level check. GitHub live rendering requires a separate inspection.
"""
from pathlib import Path
import re, xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
errors=[]
links=0
math=0
for path in sorted(ROOT.rglob("*.md")):
    if any(p in {".git","pdf-preview","node_modules"} for p in path.parts):
        continue
    content=path.read_text(encoding="utf-8")
    fences=re.findall(r"(?m)^ *[~]{3,}.*$|^ *\x60{3,}.*$",content)
    # MathJax snippets must not have raw operatorname or naked asterisks used as subscripts.
    blocks=re.findall(r"(?ms)^\x60{3}math\s*\n(.*?)^\x60{3}\s*$",content)
    inline=re.findall(r"\$\x60([^\x60\n]+)\x60\$",content)
    math+=len(blocks)+len(inline)
    for expr in blocks+inline:
        if re.search(r"\\operatorname\b|[_^]\*",expr):
            errors.append(f"{path.relative_to(ROOT)}: unsupported macro or bare-star script")
    for dest in re.findall(r"\]\(([^)\s]+)\)",content):
        if dest.startswith(("https:","http:","mailto:","#")):
            continue
        # Ignore Markdown example placeholders in source code fences; ordinary paths must exist.
        dest=dest.split("#")[0]
        if not dest: continue
        links+=1
        if not (path.parent/dest).exists():
            errors.append(f"{path.relative_to(ROOT)}: missing {dest}")
for path in sorted(ROOT.rglob("*.svg")):
    if ".git" in path.parts: continue
    try:
        if ET.parse(path).getroot().tag!="{http://www.w3.org/2000/svg}svg":
            errors.append(f"{path.relative_to(ROOT)}: not an SVG root")
    except ET.ParseError as e:
        errors.append(f"{path.relative_to(ROOT)}: {e}")
if errors:
    raise SystemExit("\n".join(errors))
print(f"PASS: {links} local Markdown paths, {math} protected math expressions, SVG XML.")

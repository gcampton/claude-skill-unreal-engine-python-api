#!/usr/bin/env python3
"""Curate raw scraped pages → clean references/ tree + grouped index.

Strips:
- Top "Source:" + Navigation block boilerplate (everything before the second `# ` heading)
- Bottom Previous/Next/Quick-search/Navigation footer
- All `[¶](...)` permalink anchors (replaced with blank line so joined defs split)
- Markdown link URLs (`[text](url)` → `text`) — filenames mirror class names so URLs are noise
- Backslash escapes for `_`, `*`, `(`, `)`

Builds:
- `references/<ClassName>.md` for every class page
- `references/index.md` grouped by C++ Module
"""

import re
import shutil
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "_raw_pages"
OUT = ROOT / "references"

PERMALINK_RE = re.compile(r'\s*\[¶\]\((?:[^"()]*|"[^"]*")*\)\s*')
LINK_RE = re.compile(r'\[([^\]]+)\]\((?:[^"()]*|"[^"]*")*\)')
ESCAPE_RE = re.compile(r'\\([_*()\[\]])')
MULTI_BLANK_RE = re.compile(r'\n{3,}')
MODULE_RE = re.compile(r'\*\*Module\*\*:\s*(\S+)')
FILENAME_RE = re.compile(r'^([A-Za-z_][\w]*?)(?:\.html)?-application_version-')


def class_name_from_file(name: str) -> str | None:
    m = FILENAME_RE.match(name)
    return m.group(1) if m else None


def clean(text: str) -> str:
    lines = text.split('\n')
    h1_indices = [i for i, l in enumerate(lines) if l.startswith('# ')]
    if len(h1_indices) >= 2:
        text = '\n'.join(lines[h1_indices[1]:])

    for marker in ('\n#### Previous topic', '\n### Quick search', '\n### Navigation'):
        text = text.split(marker, 1)[0]

    text = PERMALINK_RE.sub('\n\n', text)
    text = LINK_RE.sub(r'\1', text)
    text = ESCAPE_RE.sub(r'\1', text)
    text = MULTI_BLANK_RE.sub('\n\n', text)
    return text.strip() + '\n'


def extract_module(text: str) -> str:
    m = MODULE_RE.search(text)
    return m.group(1) if m else 'Uncategorized'


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()

    by_module: dict[str, list[str]] = defaultdict(list)
    skipped: list[str] = []

    for src in sorted(RAW.iterdir()):
        if src.name.startswith('genindex'):
            skipped.append(src.name)
            continue
        if src.name.startswith('index.html'):
            skipped.append(src.name)
            continue

        cname = class_name_from_file(src.name)
        if cname is None:
            cname = src.name.split('.html')[0].split('-application_version')[0]

        cleaned = clean(src.read_text(encoding='utf-8'))
        (OUT / f"{cname}.md").write_text(cleaned, encoding='utf-8')

        module = extract_module(cleaned)
        by_module[module].append(cname)

    # write grouped index
    lines = [
        "# Unreal Python API — Index",
        "",
        f"**{sum(len(v) for v in by_module.values())} pages** grouped by C++ source module. "
        "Filenames in `references/` mirror class names — `Read references/<ClassName>.md` for details.",
        "",
        "## Lookup tips",
        "",
        "- Class by name: `ls references/ | grep -i <name>`",
        "- Symbol across pages: `grep -rli <symbol> references/`",
        "- This index is grep-friendly — every entry is on its own line.",
        "",
        "## Modules",
        "",
    ]
    sorted_modules = sorted(by_module.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    for module, classes in sorted_modules:
        lines.append(f"- **{module}** ({len(classes)})")
    lines.append("")
    for module, classes in sorted_modules:
        lines.append(f"## {module}")
        lines.append("")
        for c in sorted(classes):
            lines.append(f"- [{c}]({c}.md)")
        lines.append("")

    (OUT / "index.md").write_text('\n'.join(lines), encoding='utf-8')

    print(f"wrote {sum(len(v) for v in by_module.values())} class pages to {OUT}")
    print(f"skipped {len(skipped)} bulk index pages")
    print(f"modules: {len(by_module)}")


if __name__ == '__main__':
    main()

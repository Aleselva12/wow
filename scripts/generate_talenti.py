#!/usr/bin/env python3
"""Genera una pagina Markdown per classe dai talenti in data/talenti/classi.csv.

Uso:
    python3 scripts/generate_talenti.py

Output: checklist/talenti/<classe>.md, un file per classe con i tre alberi.
Usa solo la libreria standard.
"""

from __future__ import annotations

import csv
import pathlib
import sys
from collections import OrderedDict

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "talenti" / "classi.csv"
OUT_DIR = ROOT / "checklist" / "talenti"


def load() -> "OrderedDict[str, OrderedDict[str, list[dict]]]":
    classes: "OrderedDict[str, OrderedDict[str, list[dict]]]" = OrderedDict()
    with SRC.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            trees = classes.setdefault(row["classe"], OrderedDict())
            trees.setdefault(row["albero"], []).append(row)
    return classes


def render(name: str, trees: "OrderedDict[str, list[dict]]") -> str:
    total = sum(len(rows) for rows in trees.values())
    lines = [
        f"# {name}",
        "",
        f"Talenti WoW Forever: {total} in {len(trees)} alberi.",
        "",
        "Fonte: wiki della community warcraft.wiki.gg, pagina \"<classe> abilities (Forever)\". "
        "Per Warrior Arms i requisiti vengono da Guildorder. "
        "Ranghi e requisiti sono quelli elencati dalla fonte; \"—\" significa nessun requisito indicato.",
        "",
    ]
    for tree, rows in trees.items():
        lines.append(f"## {tree}")
        lines.append("")
        lines.append("| Fatto | Talento | Ranghi | Requisito |")
        lines.append("|---|---|---|---|")
        for r in rows:
            req = r["requisito"].replace("|", "\\|")
            lines.append(f"| [ ] | {r['talento']} | {r['ranghi']} | {req} |")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    if not SRC.exists():
        print(f"Manca {SRC.relative_to(ROOT)}", file=sys.stderr)
        return 1
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for name, trees in load().items():
        out = OUT_DIR / f"{name.lower()}.md"
        out.write_text(render(name, trees), encoding="utf-8")
        count = sum(len(rows) for rows in trees.values())
        print(f"scritto {out.relative_to(ROOT)} ({count} talenti)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

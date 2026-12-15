#!/usr/bin/env python3
"""Genera le checklist Markdown dai file JSON in data/.

Uso:
    python3 scripts/generate_checklist.py

Ogni file in data/ descrive una zona o un dungeon. Le quest sono ordinate per
livello e, a parità di livello, per nome. Il risultato va in checklist/.
Usa solo la libreria standard.
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "checklist"


def render(doc: dict) -> str:
    title = doc.get("dungeon") or doc["zone"]
    lines: list[str] = [f"# {title}", ""]

    if "dungeon_level_range" in doc:
        lo, hi = doc["dungeon_level_range"]
        lines.append(f"Livelli dungeon: {lo}–{hi}. {doc.get('dungeon_level_note', '')}".rstrip())
        lines.append("")

    lines.append(f"Fonte: [{doc['source']}]({doc['source_url']})")
    lines.append("")
    lines.append(f"Stato dei dati: **{doc['status']}**. {doc.get('status_note', '')}".rstrip())
    lines.append("")

    quests = sorted(doc["quests"], key=lambda q: (q["level"], q["name"].lower()))
    lines.append("| Fatto | Livello | Quest | Requisito | Note |")
    lines.append("|---|---|---|---|---|")
    for q in quests:
        notes: list[str] = []
        if q.get("elite"):
            notes.append("elite")
        if q.get("faction"):
            notes.append(q["faction"])
        if q.get("hub"):
            notes.append(f"zona: {q['hub']}")
        if q.get("giver"):
            notes.append(f"da {q['giver']}")
        if q.get("notes"):
            notes.append(q["notes"])
        note_text = "; ".join(notes).replace("|", "\\|")
        lines.append(
            f"| [ ] | {q['level']} | {q['name']} | {q['requires']} | {note_text} |"
        )
    lines.append("")
    lines.append(f"Totale quest: {len(quests)}.")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    OUT_DIR.mkdir(exist_ok=True)
    files = sorted(DATA_DIR.glob("*.json"))
    if not files:
        print("Nessun file JSON in data/", file=sys.stderr)
        return 1
    for path in files:
        doc = json.loads(path.read_text(encoding="utf-8"))
        out = OUT_DIR / f"{path.stem}.md"
        out.write_text(render(doc), encoding="utf-8")
        print(f"scritto {out.relative_to(ROOT)} ({len(doc['quests'])} quest)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

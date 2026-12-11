#!/usr/bin/env python3
"""Koostab koond.md faili: AI juhised + kõik viitefailid ühes failis.

Käivita repo juurest:  python3 scripts/build_koond.py
Käivita alati pärast viitefailide muutmist, et koond.md püsiks sünkroonis.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF_DIR = ROOT / "pollumehe-nouded" / "references"
JUHEND = ROOT / "chatgpt" / "juhend.md"
OUT = ROOT / "koond.md"

# Kindel järjekord; uued failid lisanduvad lõppu tähestiku järgi.
ORDER = [
    "toetused.md",
    "nouetele-vastavus.md",
    "vaetamine-polluraamat.md",
    "taimekaitse.md",
    "seeme.md",
    "kalender.md",
    "kontrollid.md",
    "allikad.md",
]


def main() -> None:
    files = [REF_DIR / name for name in ORDER if (REF_DIR / name).exists()]
    extra = sorted(p for p in REF_DIR.glob("*.md") if p.name not in ORDER)
    files += extra

    parts = [
        "# Põllumehe nõuded – koondfail",
        "",
        "See fail on koostatud automaatselt skriptiga `scripts/build_koond.py`. "
        "Ära muuda seda käsitsi; muuda faile kaustas `pollumehe-nouded/references/` "
        "ja käivita skript uuesti.",
        "",
        "Kasutamine: kopeeri kogu see fail suvalisse AI vestlusesse ja küsi oma küsimus. "
        "Abivahend, mitte PRIA ametlik vastus. Koostanud Digipõllumees (digipollumees@gmail.com), "
        "sisu litsents CC BY 4.0.",
        "",
        "---",
        "",
        JUHEND.read_text(encoding="utf-8").strip(),
    ]
    for path in files:
        parts += [
            "",
            "---",
            "",
            f"<!-- fail: references/{path.name} -->",
            "",
            path.read_text(encoding="utf-8").strip(),
        ]
    OUT.write_text("\n".join(parts) + "\n", encoding="utf-8")
    print(f"Kirjutatud {OUT.relative_to(ROOT)} ({len(files)} viitefaili, {OUT.stat().st_size} baiti)")


if __name__ == "__main__":
    main()

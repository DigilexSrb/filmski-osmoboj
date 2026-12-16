"""Spaja data/*.json u quiz-data.js i proverava strukturu pitanja.

Pokretanje:  python build.py
"""
import json
import pathlib
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).parent
ORDER = [
    "montevideo",
    "ko-to-tamo-peva",
    "mrtav-ladan",
    "lajanje-na-zvezde",
    "balkanski-spijun",
    "kengur",
    "maratonci",
    "zona-zamfirova",
]

films, problems = [], []
for fid in ORDER:
    path = ROOT / "data" / f"{fid}.json"
    if not path.exists():
        problems.append(f"{fid}: nema fajla")
        continue
    film = json.loads(path.read_text(encoding="utf-8-sig"))
    qs = film.get("questions", [])
    for i, q in enumerate(qs, 1):
        for key in ("level", "q", "a", "wrong"):
            if key not in q:
                problems.append(f"{fid} #{i}: nedostaje '{key}'")
        if not isinstance(q.get("level"), int) or not 1 <= q["level"] <= 10:
            problems.append(f"{fid} #{i}: level van opsega")
        wrong = [w for w in q.get("wrong", []) if w.strip().lower() != q.get("a", "").strip().lower()]
        if len(wrong) < 3:
            problems.append(f"{fid} #{i}: manje od 3 netačna ponuđena odgovora")
        q["wrong"] = wrong[:3]
    film["questions"] = sorted(qs, key=lambda q: q.get("level", 0))
    levels = Counter(q.get("level") for q in qs)
    missing = [lv for lv in range(1, 11) if levels[lv] == 0]
    if missing:
        problems.append(f"{fid}: nema pitanja za nivoe {missing}")
    print(f"{fid:20s} {len(qs):3d} pitanja  po nivou: {dict(sorted(levels.items()))}")
    films.append(film)

total = sum(len(f["questions"]) for f in films)
print(f"UKUPNO: {total} pitanja u {len(films)} filmova")

out = "window.QUIZ_DATA = " + json.dumps(films, ensure_ascii=False, indent=1) + ";\n"
(ROOT / "quiz-data.js").write_text(out, encoding="utf-8")

if problems:
    print("\nUPOZORENJA:")
    for p in problems:
        print(" -", p)
    sys.exit(1)

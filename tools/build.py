"""Writes src/questions/bank.json. With --check, only makes sure the file is up to date."""
import json
import sys
from collections import Counter
from pathlib import Path

import engine
import units_a  # noqa: F401
import units_b  # noqa: F401
import interview  # noqa: F401
import zero  # noqa: F401
import bridge  # noqa: F401
import lessons  # noqa: F401

if engine.PROBLEMS:
    sys.exit("\n".join(engine.PROBLEMS))

# Questions first made for units 1 to 21 keep their numbers. The order of the file is the order of the course.
engine.LEVELS.sort(key=engine.path)
place = {lv["number"]: i for i, lv in enumerate(engine.LEVELS)}
engine.QUESTIONS.sort(key=lambda q: place[q["level"]])

OUT = Path(__file__).parent.parent / "src" / "questions" / "bank.json"
text = json.dumps({"levels": engine.LEVELS, "questions": engine.QUESTIONS}, ensure_ascii=False, indent=1) + "\n"
if "--check" in sys.argv:
    if OUT.read_text() != text:
        sys.exit("bank.json is out of date. Run: npm run questions")
else:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text)
qs = engine.QUESTIONS
print(f"{len(qs)} questions from {len({q['family'] for q in qs})} templates:", dict(Counter(q["kind"] for q in qs)))
for lv in engine.LEVELS:
    mine = [q for q in qs if q["level"] == lv["number"]]
    per = Counter(q["concept"] for q in mine)
    assert lv["track"] == "interview" or set(lv["lessons"]) == set(lv["concepts"]), (lv["unit"], set(lv["concepts"]) - set(lv["lessons"]))
    assert set(per) == set(lv["concepts"]), set(lv["concepts"]) - set(per)
    print(f"  {lv['unit']}: {len(mine)} questions, {len(per)} concepts, at least {min(per.values())} each")

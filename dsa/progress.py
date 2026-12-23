"""Run every lesson and show how far along you are."""
import re
import subprocess
import sys
from pathlib import Path

here = Path(__file__).parent
done = total = 0
lessons = sorted(here.glob("[0-9][0-9]_*.py")) + sorted(here.glob("t[0-9][0-9]_*.py"))
for lesson in lessons:
    run = subprocess.run([sys.executable, str(lesson)], capture_output=True, text=True)
    match = re.search(r"(\d+)/(\d+) solved\s*$", run.stdout)
    if not match:
        print(f"{lesson.stem:28} 💥 crashed, run it directly to see why")
        continue
    a, b = map(int, match.groups())
    done, total = done + a, total + b
    print(f"{lesson.stem:28} {'🟩' * a}{'⬜' * (b - a)} {a}/{b}")
print(f"\nTotal: {done}/{total}")

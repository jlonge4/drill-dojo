"""
DRILL MODE: spaced-repetition practice over the lessons.

Each exercise is a flash card. You write it from memory in nano, with no
autocomplete and no peeking at your old solution. Then the lesson's tests grade
it, and the result decides when you see that card again:

    first try, under a minute ->  easy: a big jump (new cards skip to 4 days)
    passed on the first try   ->  see it again later (the gap keeps growing)
    passed after retries      ->  a shorter gap
    gave up                   ->  back to tomorrow

Run it on its own:       python drill.py            (python drill.py torch, python drill.py random)
The Claude Code mod:     /drill, which uses the JSON commands at the bottom.

Progress lives in .drill/progress.json next to this file.
"""
import ast
import contextlib
import datetime as dt
import io
import json
import os
import random
import subprocess
import sys
import time
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATE_DIR = Path(os.environ.get("DRILL_STATE", HERE / ".drill"))
STATE_FILE = STATE_DIR / "progress.json"
WORK_DIR = STATE_DIR / "work"
MODES = {"dsa": "[0-9][0-9]_*.py", "torch": "t[0-9][0-9]_*.py"}
DAILY_GOAL = 5
MASTERED_DAYS = 21
CATALOG = [
    ("First Blood", "pass your first drill"),
    ("Torch Bearer", "pass a PyTorch drill"),
    ("Comeback Kid", "pass a card you once gave up on"),
    ("On Fire", "3-day streak"),
    ("Week Warrior", "7-day streak"),
    ("Unstoppable", "30-day streak"),
    ("Clean Sheet", "10 first-try passes in a row"),
    ("Goal Getter", f"do {DAILY_GOAL} drills in a day"),
    ("Mastered ...", "every card in a lesson at 21+ days"),
]
TITLES = [
    "Hello Worlder", "Loop Wrangler", "Dict Whisperer", "Pointer Juggler",
    "Stack Smasher", "Tree Climber", "Graph Walker", "Heap Hoarder",
    "Backtrack Bandit", "DP Monk", "Tensor Tamer", "Dynamo Driver",
    "Kernel Wizard",
]


# ---------------------------------------------------------------- cards

def today():
    return os.environ.get("DRILL_TODAY") or dt.date.today().isoformat()


def add_days(day, n):
    return (dt.date.fromisoformat(day) + dt.timedelta(days=n)).isoformat()


def lesson_files(mode):
    return sorted(HERE.glob(MODES[mode]))


def _head(node, lines):
    """A function's def line(s) and docstring, with the body replaced by pass."""
    start = node.decorator_list[0].lineno if node.decorator_list else node.lineno
    doc = node.body[0]
    return "\n".join(lines[start - 1:doc.end_lineno]) + "\n" + " " * doc.col_offset + "pass"


def parse_lesson(path):
    """Cards are built from the AST, so your filled-in lesson never leaks into a drill."""
    src = path.read_text()
    tree = ast.parse(src)
    lines = src.splitlines()
    title = (ast.get_docstring(tree) or path.stem).strip().splitlines()[0]
    imports = [
        ast.get_source_segment(src, node) for node in tree.body
        if isinstance(node, (ast.Import, ast.ImportFrom))
        and getattr(node, "module", None) != "checker"
    ]
    cards = []
    for node in tree.body:
        if not isinstance(node, (ast.FunctionDef, ast.ClassDef)) or not ast.get_docstring(node):
            continue
        if isinstance(node, ast.FunctionDef):
            stub = _head(node, lines)
        else:
            doc = node.body[0]
            parts = ["\n".join(lines[node.lineno - 1:doc.end_lineno])]
            parts += [_head(m, lines) for m in node.body if isinstance(m, ast.FunctionDef)]
            stub = "\n\n".join(parts)
        cards.append({"id": f"{path.stem}:{node.name}", "lesson": path.stem,
                      "name": node.name, "title": title, "stub": stub, "imports": imports})
    return cards


def all_cards(mode):
    return [card for path in lesson_files(mode) for card in parse_lesson(path)]


def mode_of(card_id):
    return "torch" if card_id.startswith("t") else "dsa"


# ---------------------------------------------------------------- state

def load():
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text())
    return {"cards": {}, "xp": 0, "days": {}, "achievements": {},
            "current": None, "clean_run": 0, "best_clean_run": 0}


def save(state):
    STATE_DIR.mkdir(exist_ok=True)
    tmp = STATE_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=1))
    tmp.replace(STATE_FILE)


def streak(state):
    days, day, count = state["days"], today(), 0
    if not days.get(day, {}).get("done"):
        day = add_days(day, -1)  # today doesn't count yet, but it isn't broken
    while days.get(day, {}).get("done"):
        count += 1
        day = add_days(day, -1)
    return count


def best_streak(state):
    best = run = 0
    previous = None
    for day in sorted(d for d, v in state["days"].items() if v.get("done")):
        run = run + 1 if previous and add_days(previous, 1) == day else 1
        best, previous = max(best, run), day
    return best


def level_info(xp):
    level = 1
    while 50 * (level + 1) * level <= xp:  # level L starts at 50 * L * (L - 1) XP
        level += 1
    start, end = 50 * level * (level - 1), 50 * (level + 1) * level
    return {"level": level, "title": TITLES[min(level - 1, len(TITLES) - 1)],
            "into": xp - start, "span": end - start}


# ---------------------------------------------------------------- picking

def snoozed(state):
    """Cards put down today (backed out of or skipped), so they don't get dealt again right away."""
    return {i for i, day in state.get("snoozed", {}).items() if day == today()}


def snooze(state, card_id):
    state["snoozed"] = {i: d for i, d in state.get("snoozed", {}).items() if d == today()}
    state["snoozed"][card_id] = today()


def pick_random(state, cards):
    """Due reviews first (in random order), then the next new card of a random lesson."""
    seen, day = state["cards"], today()
    cards = [c for c in cards if c["id"] not in snoozed(state)] or cards
    due = [c for c in cards if c["id"] in seen and seen[c["id"]]["due"] <= day]
    if due:
        return random.choice(due), "review"
    next_new = {}
    for c in cards:
        if c["id"] not in seen:
            next_new.setdefault(c["lesson"], c)  # each lesson's first unseen card
    if next_new:
        return random.choice(list(next_new.values())), "new"
    return random.choice(cards), "practice"


def pick(state, mode, query=None):
    """Due reviews first (most overdue first), then new cards in lesson order."""
    cards = all_cards(mode)
    if query == "random":
        return pick_random(state, cards)
    if query:
        cards = [c for c in cards if c["lesson"].startswith(query) or c["name"] == query
                 or query in c["lesson"]]
        if not cards:
            return None, None
    day = today()
    seen = state["cards"]
    if not query:
        cards = [c for c in cards if c["id"] not in snoozed(state)]
    due = sorted((c for c in cards if c["id"] in seen and seen[c["id"]]["due"] <= day),
                 key=lambda c: seen[c["id"]]["due"])
    if due:
        return due[0], "review"
    new = [c for c in cards if c["id"] not in seen]
    if new:
        return new[0], "new"
    if query:  # everything here is learned and not due, so cram the stalest one
        return min(cards, key=lambda c: seen[c["id"]]["last"]), "practice"
    return None, None


def start(state, mode, query=None):
    current = state.get("current")
    if current and mode_of(current["id"]) == mode and Path(current["path"]).exists():
        card = next((c for c in all_cards(mode) if c["id"] == current["id"]), None)
        wanted = not query or query == "random" or (card and (card["lesson"].startswith(query) or query in (card["name"], card["lesson"])))
        if card and wanted:
            current["started"] = time.time()  # time this sitting, not the time since the card was dealt
            save(state)
            return {**current, "resumed": True}
    card, kind = pick(state, mode, query)
    if not card:
        return None
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    path = WORK_DIR / f"{card['lesson']}__{card['name']}.py"
    label = {"new": "new card", "review": "review", "practice": "extra practice (not due)"}[kind]
    header = [
        f"# {card['title']}  |  {card['name']}  |  {label}",
        "# Write it, then press ctrl+X to save and grade.",
        "# Exit without changing anything to back out.",
    ]
    imports = "\n".join(card["imports"])
    text = "\n".join(header) + "\n" + (imports + "\n\n\n" if imports else "\n") + card["stub"] + "\n"
    path.write_text(text)
    state["current"] = {"id": card["id"], "name": card["name"], "title": card["title"],
                        "kind": kind, "path": str(path), "attempts": 0,
                        "started": time.time(), "original": text}
    save(state)
    return {**state["current"], "resumed": False}


# ---------------------------------------------------------------- testing

def run_tests(lesson, name, path):
    """Run only this card's checks from the lesson, against the user's file. Runs in a child process."""
    sys.path.insert(0, str(HERE))
    import checker

    lesson_path = HERE / f"{lesson}.py"
    head, tail = lesson_path.read_text().split('if __name__ == "__main__":', 1)
    ns = {"__name__": "__drill__"}
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(compile(head, str(lesson_path), "exec"), ns)
        try:
            exec(compile(Path(path).read_text(), path, "exec"), ns)
        except SyntaxError as e:
            return False, "".join(traceback.format_exception_only(e)).strip()
        except Exception as e:
            line = traceback.extract_tb(e.__traceback__)[-1].lineno
            return False, f"{type(e).__name__}: {e} (line {line})"
        if name not in ns:
            return False, f"Couldn't find `{name}` in your file. Did you rename it?"

        real_check = checker.check

        def only_this_card(func, *cases, **kw):
            owners = {getattr(f, "__qualname__", "").split(".")[0] for f in kw.get("uses") or [func]}
            if func.__name__ == name or name in owners:
                real_check(func, *cases, **kw)

        ns["check"], ns["summary"] = only_this_card, lambda: None
        exec(compile("if True:" + tail, str(lesson_path), "exec"), ns)
    results = checker._results
    report = out.getvalue().rstrip()
    if len(report) > 3000:
        report = report[:3000] + "\n..."
    return bool(results) and all(results), report


def test_card(card_id, path):
    lesson, name = card_id.split(":")
    try:
        run = subprocess.run([sys.executable, str(Path(__file__).resolve()), "_test", lesson, name, path],
                             cwd=HERE, capture_output=True, text=True, timeout=300)
    except subprocess.TimeoutExpired:
        return False, "Your code ran for over 5 minutes, so it was stopped."
    for line in reversed(run.stdout.splitlines()):
        if line.startswith("@@RESULT "):
            result = json.loads(line[len("@@RESULT "):])
            return result["passed"], result["report"]
    return False, (run.stdout + run.stderr).strip()[-3000:] or "The test run crashed."


def solution_for(card_id):
    lesson, name = card_id.split(":")
    path = HERE / "solutions" / f"{lesson}.py"
    src = path.read_text()
    for node in ast.parse(src).body:
        if getattr(node, "name", None) == name:
            return ast.get_source_segment(src, node)
    return "(no solution found)"


# ---------------------------------------------------------------- grading

def schedule(card, rating):
    """A small version of the SM-2 algorithm Anki uses."""
    if rating == "again":
        card.update(reps=0, interval=1, ease=max(1.3, card["ease"] - 0.2), lapses=card["lapses"] + 1)
    elif rating == "easy":
        card["interval"] = 4 if card["reps"] == 0 else round(max(card["interval"] + 1, card["interval"] * card["ease"] * 1.3))
        card["ease"] = min(3.0, card["ease"] + 0.15)
        card["reps"] += 1
    elif rating == "hard":
        card["interval"] = 1 if card["reps"] == 0 else max(card["interval"] + 1, round(card["interval"] * 1.2))
        card["ease"] = max(1.3, card["ease"] - 0.15)
        card["reps"] += 1
    else:
        card["interval"] = [1, 3][card["reps"]] if card["reps"] < 2 else round(card["interval"] * card["ease"])
        card["reps"] += 1
    card["due"] = add_days(today(), card["interval"])


def record(state, rating):
    """Apply a result for the current card. Returns what happened, for display."""
    current = state["current"]
    card_id, kind, day = current["id"], current["kind"], today()
    card = state["cards"].setdefault(card_id, {"reps": 0, "interval": 0, "ease": 2.5, "lapses": 0,
                                               "due": day, "last": day, "history": []})
    had_lapsed = card["lapses"] > 0
    old_level = level_info(state["xp"])["level"]

    if kind == "practice" and rating != "again":
        pass  # cramming a card that isn't due doesn't stretch its interval
    else:
        schedule(card, rating)
    card["last"] = day
    card["history"].append([day, rating])

    seconds = time.time() - current["started"]
    xp = {"again": 2, "hard": 10, "good": 15 if kind == "new" else 20, "easy": 15 if kind == "new" else 20}[rating]
    if kind == "practice" and rating != "again":
        xp = 5
    if rating in ("good", "easy") and seconds < 180:
        xp += 5  # speed bonus
    xp = round(xp * (1 + 0.1 * min(streak(state), 5)))

    stats = state["days"].setdefault(day, {"done": 0, "reviews": 0, "recalled": 0, "xp": 0})
    stats["done"] += 1
    if kind == "review":
        stats["reviews"] += 1
        stats["recalled"] += rating != "again"
    if stats["done"] == DAILY_GOAL:
        xp += 25

    state["clean_run"] = state["clean_run"] + 1 if rating in ("good", "easy") else 0
    state["best_clean_run"] = max(state["best_clean_run"], state["clean_run"])

    new_badges = []

    def award(name, why):
        if name not in state["achievements"]:
            state["achievements"][name] = {"day": day, "why": why}
            new_badges.append(name)

    if rating != "again":
        award("First Blood", "pass your first drill")
        if mode_of(card_id) == "torch":
            award("Torch Bearer", "pass a PyTorch drill")
        if had_lapsed:
            award("Comeback Kid", "pass a card you once gave up on")
    s = streak(state)
    for need, name in [(3, "On Fire"), (7, "Week Warrior"), (30, "Unstoppable")]:
        if s >= need:
            award(name, f"{need}-day streak")
    if state["clean_run"] >= 10:
        award("Clean Sheet", "10 first-try passes in a row")
    if stats["done"] >= DAILY_GOAL:
        award("Goal Getter", f"do {DAILY_GOAL} drills in a day")
    lesson = card_id.split(":")[0]
    lesson_cards = [c["id"] for c in parse_lesson(HERE / f"{lesson}.py")]
    if all(state["cards"].get(c, {}).get("interval", 0) >= MASTERED_DAYS for c in lesson_cards):
        award(f"Mastered {lesson}", "every card in a lesson at 21+ days")
    xp += 25 * len(new_badges)

    state["xp"] += xp
    stats["xp"] += xp
    state.setdefault("log", []).append({"id": card_id, "name": current["name"], "rating": rating,
                                         "day": day, "xp": xp, "due": card["due"]})
    state["log"] = state["log"][-50:]
    state["current"] = None
    save(state)
    info = level_info(state["xp"])
    return {"rating": rating, "xp": state["xp"], "into": info["into"], "span": info["span"],
            "old_level": old_level, "kind": kind, "attempts": current["attempts"], "title_card": current["title"], "xp_gained": xp, "next_in_days": card["interval"] if kind != "practice" else None,
            "due": card["due"], "streak": s, "level": info["level"], "title": info["title"],
            "leveled_up": info["level"] > old_level, "achievements": new_badges,
            "today_done": stats["done"], "goal": DAILY_GOAL, "seconds": round(seconds)}


def grade(state):
    current = state.get("current")
    if not current:
        return {"status": "none"}
    text = Path(current["path"]).read_text()
    if text == current["original"]:
        snooze(state, current["id"])
        state["current"] = None
        save(state)
        return {"status": "unchanged", "name": current["name"]}
    passed, report = test_card(current["id"], current["path"])
    if not passed:
        current["attempts"] += 1
        save(state)
        return {"status": "failed", "name": current["name"], "report": report, "attempts": current["attempts"]}
    quick = time.time() - current["started"] < 60
    rating = "hard" if current["attempts"] else "easy" if quick else "good"
    return {"status": "passed", "name": current["name"], "report": report, **record(state, rating)}


def give_up(state):
    current = state.get("current")
    if not current:
        return {"status": "none"}
    name, card_id = current["name"], current["id"]
    return {"status": "gave_up", "name": name, "solution": solution_for(card_id), **record(state, "again")}


def skip(state):
    current = state.get("current")
    if current:
        snooze(state, current["id"])
    state["current"] = None
    save(state)
    return {"status": "skipped" if current else "none", "name": current and current["name"]}


# ---------------------------------------------------------------- stats

def stats(state):
    day = today()
    info = level_info(state["xp"])
    lessons, due, new = [], {}, {}
    for mode in MODES:
        due[mode] = new[mode] = 0
        for path in lesson_files(mode):
            cards = [c["id"] for c in parse_lesson(path)]
            seen = [state["cards"][c] for c in cards if c in state["cards"]]
            lesson_due = sum(c["due"] <= day for c in seen)
            due[mode] += lesson_due
            new[mode] += len(cards) - len(seen)
            lessons.append({"lesson": path.stem, "mode": mode, "total": len(cards), "due": lesson_due,
                            "mastered": sum(c["interval"] >= MASTERED_DAYS for c in seen),
                            "learning": sum(c["interval"] < MASTERED_DAYS for c in seen)})
    month = [state["days"].get(add_days(day, -i), {}) for i in range(30)]
    reviews = sum(d.get("reviews", 0) for d in month)
    recalled = sum(d.get("recalled", 0) for d in month)
    week = []
    for i in range(13, -1, -1):
        d = state["days"].get(add_days(day, -i), {})
        week.append({"day": add_days(day, -i), "done": d.get("done", 0),
                     "retention": d["recalled"] / d["reviews"] if d.get("reviews") else None})
    # 12 weeks for the heatmap, Monday-first columns, ending with this week
    this_monday = add_days(day, -dt.date.fromisoformat(day).weekday())
    first = add_days(this_monday, -77)
    heat = [state["days"].get(d, {}).get("done", 0) if d <= day else None
            for d in (add_days(first, i) for i in range(84))]
    log = state.get("log") or sorted(  # older progress files have no log, so rebuild one from history
        ({"id": cid, "name": cid.split(":")[1], "rating": r, "day": d, "xp": None, "due": c["due"]}
         for cid, c in state["cards"].items() for d, r in c["history"]), key=lambda x: x["day"])
    recent = []
    for entry in reversed(log[-8:]):
        due_in = (dt.date.fromisoformat(state["cards"].get(entry["id"], entry)["due"]) - dt.date.fromisoformat(day)).days
        recent.append({**entry, "lesson": entry["id"].split(":")[0], "due_in": due_in})
    tomorrow = add_days(day, 1)
    current = state.get("current")
    return {
        **info, "xp": state["xp"], "streak": streak(state),
        "best_streak": best_streak(state), "today_done": state["days"].get(day, {}).get("done", 0),
        "goal": DAILY_GOAL, "due": due, "new": new,
        "due_tomorrow": sum(c["due"] <= tomorrow for c in state["cards"].values()),
        "retention_30d": recalled / reviews if reviews else None, "reviews_30d": reviews,
        "learned": len(state["cards"]),
        "mastered": sum(c["interval"] >= MASTERED_DAYS for c in state["cards"].values()),
        "recent": recent, "days": week, "heat": heat, "heat_start": first, "lessons": lessons,
        "heat_months": [[w, dt.date.fromisoformat(add_days(first, 7 * w)).strftime("%b")] for w in range(12)
                        if w == 0 or add_days(first, 7 * w)[5:7] != add_days(first, 7 * w - 7)[5:7]],
        "catalog": [{"name": n, "why": w} for n, w in CATALOG], "clean_run": state["clean_run"],
        "achievements": sorted(({"name": k, **v} for k, v in state["achievements"].items()),
                               key=lambda a: a["day"], reverse=True),
        "current": current and {k: current[k] for k in ("id", "name", "title", "kind", "attempts")},
    }


# ---------------------------------------------------------------- terminal play

def editor_command(path):
    """GNU nano with drill.nanorc. macOS's /usr/bin/nano is really pico, which types real tabs."""
    nano = "/opt/homebrew/bin/nano" if Path("/opt/homebrew/bin/nano").exists() else "nano"
    return [nano, "--rcfile", str(HERE / "drill.nanorc"), path]


def play(mode, query):
    """The whole loop without Claude Code: nano, grade, repeat."""
    state = load()
    card = start(state, mode, query)
    if not card:
        print("All caught up! Nothing is due. Try: python drill.py <lesson number>")
        return
    while True:
        subprocess.run(editor_command(card["path"]))
        result = grade(load())
        if result["status"] == "unchanged":
            print("Backed out. Run it again to pick up where you left off.")
            return
        if result["status"] == "passed":
            print(result["report"])
            gap = result["next_in_days"]
            print(f"\n+{result['xp_gained']} XP   next review in {gap} day(s)" if gap
                  else f"\n+{result['xp_gained']} XP")
            if result["leveled_up"]:
                print(f"LEVEL UP: level {result['level']}, {result['title']}")
            for badge in result["achievements"]:
                print(f"Achievement unlocked: {badge}")
            return
        print(result["report"])
        answer = input("\n[Enter] try again   [g] give up and see the solution   [q] quit: ").strip().lower()
        if answer == "g":
            print("\n" + give_up(load())["solution"])
            return
        if answer == "q":
            return


def main(argv):
    if argv and argv[0] == "_test":
        passed, report = run_tests(*argv[1:4])
        print("@@RESULT " + json.dumps({"passed": passed, "report": report}))
        return
    if argv and argv[0] == "json":  # used by the Claude Code mod
        command, rest = argv[1], argv[2:]
        state = load()
        mode = rest[0] if rest and rest[0] in MODES else "dsa"
        query = next((a for a in rest if a not in MODES), None)
        result = {
            "start": lambda: start(state, mode, query) or {"status": "caught_up", "mode": mode},
            "grade": lambda: grade(state),
            "giveup": lambda: give_up(state),
            "skip": lambda: skip(state),
            "stats": lambda: stats(state),
        }[command]()
        print(json.dumps(result))
        return
    mode = "torch" if argv and argv[0] == "torch" else "dsa"
    rest = argv[1:] if argv and argv[0] in MODES else argv
    play(mode, rest[0] if rest else None)


if __name__ == "__main__":
    main(sys.argv[1:])

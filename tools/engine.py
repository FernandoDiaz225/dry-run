"""Turns questions written in tools/units into JSON for the app.

No answer is typed by hand when code can give it. Printed output comes from running the snippet, wrong options come
from running versions with a typical mistake, every "find the bug" is shown to fail and its fix to pass, and "put in
order" accepts every order that really works.
"""
import ast
import contextlib
import io
import itertools
import random
import re
import sqlite3
import sys

LEVELS, QUESTIONS, PROBLEMS = [], [], []
MAX_LINES, MAX_WIDTH = 24, 44
STEP_LIMIT = 20_000


class TooLong(Exception):
    pass


def run(code, pre="", watch=None):
    """Runs code and returns (what it printed, the watched variables each time the first loop line was reached)."""
    lines = code.split("\n")
    loop = next((i + 1 for i, l in enumerate(lines) if re.match(r"\s*(while|for) ", l)), None)
    steps, rows = 0, []

    def trace(frame, event, _):
        nonlocal steps
        if frame.f_code.co_filename != "<q>":
            return None
        if event == "line":
            steps += 1
            if steps > STEP_LIMIT:
                raise TooLong
            if watch and frame.f_lineno == loop:
                have = {**frame.f_globals, **frame.f_locals}
                if all(v in have for v in watch):
                    rows.append([show(have[v]) for v in watch])
        return trace

    env = {}
    out = io.StringIO()
    exec(compile(pre, "<pre>", "exec"), env)
    old = sys.gettrace()
    with contextlib.redirect_stdout(out):
        sys.settrace(trace)
        try:
            exec(compile(code, "<q>", "exec"), env)
        finally:
            sys.settrace(old)
    run.steps = steps
    return out.getvalue().rstrip("\n"), rows


def show(v):
    if type(v).__name__ == "Node":
        return f"node {v.val}"
    if type(v).__name__ == "deque":
        return str(list(v))
    return repr(v)


def attempt(code, pre=""):
    """Like run, but a crash becomes the kind of answer a person would give."""
    try:
        return run(code, pre)[0]
    except TooLong:
        return "It never stops"
    except RecursionError:
        return "It never stops"
    except Exception as e:  # noqa: BLE001
        return type(e).__name__


def near(text):
    """Believable wrong outputs for when the mistakes above are not enough."""
    try:
        v = ast.literal_eval(text)
    except (ValueError, SyntaxError):
        v = text
    if isinstance(v, bool):
        return [str(not v), "None", "It crashes"]
    if v is None:
        return ["0", "False", "It crashes"]
    if isinstance(v, int):
        return [str(x) for x in (v + 1, v - 1, v + 2, v * 2, v + 3) if x >= 0 or v < 0]
    if isinstance(v, list):
        return [str(x) for x in (v[:-1], v[1:], v[::-1], v[:-2], v + v[-1:], []) if x != v]
    if isinstance(v, dict):
        keys = list(v)
        return [str(x) for x in ({k: v[k] for k in keys[:-1]}, dict.fromkeys(keys, 1), {k: v[k] for k in keys[1:]}, {k: n for n, k in enumerate(keys)}) if x != v]
    if isinstance(v, float):
        return [str(x) for x in (v + 1, round(v), v * 2, v - 0.5, v + 0.5) if str(x) != text]
    v = str(v)
    if "\n" in v:
        w = v.split("\n")
        return ["\n".join(x) for x in (w[::-1], w[:-1], w[1:], [*w, w[-1]], w[1:] + w[:1], w[:1])]
    if "[" in v:
        # Change the numbers and keep the brackets where they are.
        nums = list(re.finditer(r"\d+", v))
        bump = [v[:m.start()] + str(int(m.group()) + 1) + v[m.end():] for m in nums]
        return [re.sub(r"\[([^\]]*)\]", lambda m: "[" + ", ".join(m.group(1).split(", ")[::-1]) + "]", v), *bump[::-1]]
    if " " in v:
        w = v.split(" ")
        return [" ".join(x) for x in (w[::-1], w[1:] + w[:1], w[:-1], w[1:], w[1:2] + w[:1] + w[2:])]
    return [v[::-1], v[:-1], v[1:], "None"]


def level(title, short, **concepts):
    """Starts a unit. Saved progress uses the number, so it never changes: 1 to 21 in the order they were first made,
    and 1000 + 100 * a + b for a unit "a.b", which sits between unit a and the one after it."""
    track = "interview" if short.startswith("Interview") else "course"
    if "." in short:
        a, b = map(int, short.split()[1].split("."))
        number = 1000 + 100 * a + b
    else:
        number = sum(lv["number"] < 1000 for lv in LEVELS) + 1
    LEVELS.append({"number": number, "track": track, "title": title, "unit": short, "concepts": concepts, "lessons": {}})


def path(lv):
    """Where a unit comes: the course in order, with 1.1 after 1, then the interview sets."""
    return lv["track"] == "interview", [int(x) for x in lv["unit"].split()[1].split(".")]


def lesson(concept, text, code=None, pre="", unit=None, figure=None):
    """A short explanation, shown before the first question on a concept. The example is run to get what it prints."""
    lv = next(x for x in LEVELS if x["unit"] == unit) if unit else LEVELS[-1]
    assert concept in lv["concepts"], concept
    assert concept not in lv["lessons"], f"{concept} has two lessons"
    assert len(text) <= 330, f"{concept}: lesson too long ({len(text)})"
    made = {"text": text}
    if code:
        code = code.strip("\n")
        assert len(code.split("\n")) <= 14 and max(map(len, code.split("\n"))) <= MAX_WIDTH, concept
        made |= {"code": code, "prints": attempt(code, pre)}
        assert made["prints"], concept
    if figure:
        made["figure"] = figure
    lv["lessons"][concept] = made


def add(concept, kind, diff, question, hint, why, family, **more):
    lv = LEVELS[-1]
    assert concept in lv["concepts"], concept
    code = more.get("code", "")
    lines = code.split("\n")
    assert len(lines) <= MAX_LINES, (family, len(lines))
    assert max(map(len, lines)) <= MAX_WIDTH, (family, max(lines, key=len))
    n = sum(q["family"] == family for q in QUESTIONS)
    QUESTIONS.append({"id": f"{family}{'abcdefgh'[n]}", "family": family, "level": lv["number"], "concept": concept,
                      "kind": kind, "difficulty": diff, "question": question, **more, "hint": hint, "explanation": why})


def new_family(concept):
    n = len({q["family"] for q in QUESTIONS if q["level"] == LEVELS[-1]["number"] and q["concept"] == concept})
    return f"{LEVELS[-1]['unit'][0].lower()}{LEVELS[-1]['unit'].split()[1]}-{concept}-{n + 1}"


def fill(text, values):
    for key, value in values.items():
        text = text.replace("@" + key, str(value))
    assert "@" not in text, text
    return text


def choose(answer, wrong, family):
    options = [answer]
    for w in wrong:
        if w not in options and len(options) < 4:
            options.append(w)
    assert len(options) == 4, (family, options)
    random.Random(family + answer).shuffle(options)
    return options, options.index(answer)


def out(concept, diff, code, hint, why, variants=({},), slips=(), wrong=(), q="What does this print?", watch=None,
        pre="", figure=None, last=False):
    """What does this print? `slips` are (right, mistaken) edits that are run to make the wrong options."""
    code, family = code.strip("\n"), new_family(concept)
    for v in variants:
        src, setup = fill(code, v), fill(pre, v)
        answer, rows = run(src, setup, watch.split() if watch else None)
        bad = []
        for a, b in slips:
            a, b = fill(a, v), fill(b, v)
            assert a in src, (family, a)
            bad.append(attempt(src.replace(a, b), setup))
        if last:
            answer, bad = answer.split("\n")[-1], [b.split("\n")[-1] for b in bad]
        assert answer != "", family
        options, right = choose(answer, [*bad, *[fill(w, v) for w in wrong], *near(answer)], family)
        more = {"code": src, "options": options, "answer": [right]}
        if figure:
            more["figure"] = figure(**v)
        if rows:
            keep = rows if len(rows) <= 9 else rows[:4] + [["…"] * len(rows[0])] + rows[-4:]
            more["trace"] = {"names": watch.split(), "rows": keep}
        add(concept, "output", diff, fill(q, v), hint, fill(why, {**v, "OUT": answer}), family, **more)


def err(concept, diff, code, hint, why, wrong, variants=({},), q="What happens when you run this?"):
    """The code crashes. Running it gives the name of the error."""
    code, family = code.strip("\n"), new_family(concept)
    for v in variants:
        src = fill(code, v)
        answer = attempt(src)
        assert answer.endswith("Error"), (family, answer)
        options, right = choose(answer, [fill(w, v) for w in wrong], family)
        add(concept, "choice", diff, q, hint, fill(why, v), family, code=src, options=options, answer=[right])


def mc(concept, diff, question, answer, wrong, hint, why, code=None, figure=None):
    family = new_family(concept)
    assert len(answer) <= max(map(len, wrong)) + 9, f"{answer}: the longest option gives it away"
    options, right = choose(answer, wrong, family)
    more = {"options": options, "answer": [right]}
    if code:
        more["code"] = code.strip("\n")
        compile(more["code"], family, "exec")
    if figure:
        more["figure"] = figure
    add(concept, "choice", diff, question, hint, why, family, **more)


GROWTH = {"O(1)": (0.99, 1.02), "O(log n)": (1.02, 1.5), "O(n)": (1.8, 2.12), "O(n log n)": (2.15, 2.6), "O(n²)": (3.5, 4.3), "O(2ⁿ)": None}


def bigo(concept, diff, code, answer, hint, why, make="list(range(n))", hidden=False, space=False):
    """How does the time grow? Checked by counting executed lines at two sizes, unless a built-in hides the work."""
    code, family = code.strip("\n"), new_family(concept)
    if not (hidden or space or GROWTH[answer] is None):
        name = re.search(r"def (\w+)", code).group(1)
        counts = []
        for n in (128, 256):
            global STEP_LIMIT
            old, STEP_LIMIT = STEP_LIMIT, 10**7
            arg = make.replace("list(range(n))", f"list(range({n}))") if "list" in make else str(n)
            run(code + f"\n{name}({arg})")
            STEP_LIMIT = old
            counts.append(run.steps)
        low, high = GROWTH[answer]
        assert low <= counts[1] / counts[0] <= high, (family, answer, counts[1] / counts[0])
    options, right = choose(answer, [o for o in random.Random(family).sample(list(GROWTH), 6) if o != "O(2ⁿ)"], family)
    what = "How much extra memory does this use as n grows?" if space else "How does the running time grow with n?"
    add(concept, "choice", diff, what, hint, why, family, code=code, options=options, answer=[right])


def bug(concept, diff, goal, code, right, mistaken, test, hint, why, pre=""):
    """One line is wrong. The working code must pass the test and the broken code must not."""
    code, family = code.strip("\n"), new_family(concept)
    assert code.count(right) == 1, (family, right)
    broken = code.replace(right, mistaken)
    good, bad = attempt(f"{code}\nprint({test[0]})", pre), attempt(f"{broken}\nprint({test[0]})", pre)
    assert good == test[1] and bad != test[1], (family, good, bad)
    a, b = code.split("\n"), broken.split("\n")
    at = [i for i, (x, y) in enumerate(zip(a, b)) if x != y]
    assert len(a) == len(b) and len(at) == 1, family
    maker = "".join(f" {name} turns a list into {what}." for name, what in (("make", "a linked list"), ("grow", "a tree, level by level")) if f"{name}(" in test[0])
    add(concept, "bug", diff, f"{goal} One line is wrong. Tap it.", hint,
        why, family, code=broken, answer=at, fix=a[at[0]].strip(), result=f"{test[0]} should give {good}. As written: {bad}.{maker}")


def order(concept, diff, goal, code, tests, hint, why, pre="", keep=1):
    """Put the lines in order. Every order that passes the tests is accepted.

    The first `keep` lines are given."""
    code, family = code.strip("\n"), new_family(concept)
    head, lines = "\n".join(code.split("\n")[:keep]), code.split("\n")[keep:]
    assert 3 <= len(lines) <= 7 and len(set(lines)) == len(lines), family
    want = [attempt(f"{code}\nprint({t})", pre) for t in tests]
    assert not any("Error" in w for w in want), (family, want)
    global STEP_LIMIT
    old, STEP_LIMIT, valid = STEP_LIMIT, 400, []
    for p in itertools.permutations(range(len(lines))):
        src = "\n".join([head, *(lines[i] for i in p)])
        try:
            compile(src, "x", "exec")
        except SyntaxError:
            continue
        if all(attempt(f"{src}\nprint({t})", pre) == w for t, w in zip(tests, want)):
            valid.append(list(p))
    STEP_LIMIT = old
    put(concept, diff, goal, hint, why, family, head, lines, valid)


def put(concept, diff, goal, hint, why, family, head, lines, valid):
    assert valid[0] == list(range(len(lines))), family
    # Show the lines in an order that is not already right.
    mixed = list(range(len(lines)))
    rng = random.Random(family)
    while mixed in valid:
        rng.shuffle(mixed)
    back = {old_i: new_i for new_i, old_i in enumerate(mixed)}
    add(concept, "order", diff, f"Put the lines in order. {goal}", hint, why, family, head=head,
        lines=[lines[i] for i in mixed], answer=[back[i] for i in valid[0]], valid=[[back[i] for i in v] for v in valid])


TABLES = """
CREATE TABLE people (id INTEGER, name TEXT, dept TEXT, pay INTEGER);
INSERT INTO people VALUES (1,'Ana','web',90),(2,'Leo','web',70),(3,'Sam','ops',70),(4,'Mia','ops',50),(5,'Eli',NULL,60);
CREATE TABLE orders (id INTEGER, person_id INTEGER, total INTEGER);
INSERT INTO orders VALUES (1,1,20),(2,1,35),(3,3,10),(4,9,15);
"""
PEOPLE = "people\nid name dept pay\n1  Ana  web  90\n2  Leo  web  70\n3  Sam  ops  70\n4  Mia  ops  50\n5  Eli  NULL 60"
ORDERS = "orders\nid person_id total\n1  1         20\n2  1         35\n3  3         10\n4  9         15"


def ask(query):
    """Runs a query on the two small tables and returns its rows."""
    db = sqlite3.connect(":memory:")
    db.executescript(TABLES)
    try:
        return db.execute(query).fetchall()
    finally:
        db.close()


def sql(concept, diff, query, hint, why, slips=(), wrong=(), tables=(PEOPLE, ORDERS), rows=False):
    """What does this query return? The answer and the wrong options come from a real database."""
    query, family = query.strip("\n"), new_family(concept)

    def result(text):
        got = ask(text)
        return str(len(got)) if rows else ", ".join(" ".join("NULL" if v is None else f"{v:g}" if isinstance(v, float) else str(v) for v in r) for r in got) or "No rows"
    answer = result(query)
    bad = []
    for a, b in slips:
        assert a in query, (family, a)
        bad.append(result(query.replace(a, b)))
    options, right = choose(answer, [*bad, *wrong], family)
    add(concept, "output", diff, "How many rows does this return?" if rows else "What does this return?", hint, why, family,
        code=query, options=options, answer=[right], figure="\n\n".join(tables))


def sql_order(concept, diff, goal, query, hint, why):
    """Put the clauses in order. Every order is run, and those that give the same rows are accepted."""
    head, *lines = query.strip("\n").split("\n")
    family = new_family(concept)
    want, valid = ask(query), []
    for p in itertools.permutations(range(len(lines))):
        with contextlib.suppress(sqlite3.Error):
            if ask("\n".join([head, *(lines[i] for i in p)])) == want:
                valid.append(list(p))
    put(concept, diff, goal, hint, why, family, head, lines, valid)


def report(make):
    """Collects problems so that one run shows all of them."""
    def wrapped(concept, *args, **kwargs):
        try:
            make(concept, *args, **kwargs)
        except Exception as e:  # noqa: BLE001
            PROBLEMS.append(f"{LEVELS[-1]['unit']} {concept}: {type(e).__name__} {e}")
    return wrapped


out, mc, err, bigo, bug, order, sql, sql_order, lesson = map(report, (out, mc, err, bigo, bug, order, sql, sql_order, lesson))

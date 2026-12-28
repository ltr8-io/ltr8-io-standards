"""Tests of ``ltr8cases.py``: a small hub of its own, checked right and then wrong, one variant for
each fault the checker reports, and each kind of plant run on it.

Run from ``conformance/tools``: ``python3 -m unittest``.
"""

from __future__ import annotations

import contextlib
import copy
import dataclasses
import hashlib
import io
import itertools
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from collections.abc import Callable
from fractions import Fraction
from pathlib import Path

import ltr8cases as lc
import sync

HERE = Path(__file__).resolve().parent
# The contract of docs/case-format.md, from its first marker to its last, as sync.py writes it.
CONTRACT = sync.contract()

# The hub's check.py, as source: the tests run it, and the plant reads it from beside the tool.
CHECK = """
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ltr8cases as lc  # noqa: E402

WORD = {
    "allow_upper": lc.a_bool,
    "length": lc.an_int(0),
    "max_digits": lc.an_int(1),
    "max_length": lc.an_int(0),
    "min_length": lc.an_int(0),
    "set": lc.strings(),
}
SPEC = lc.Spec(
    {
        "word": lc.Format(
            "word",
            writes=True,
            octets=True,
            written=True,
            options=WORD,
            reasons={"CHAR": True, "EMPTY": False, "SAME": True, "DIGIT": True, "LONG": False},
            write_reasons=frozenset({"UNSPELLABLE", "SAME"}),
            constraints=frozenset({"length", "max_length", "min_length", "set"}),
            defaults=frozenset({"max_length"}),
            options_refused=True,
            value=lc.an_object({"w": lc.a_string()}),
            plain_write_options=frozenset({"allow_upper"}),
            digit_bounds={"max_digits": "DIGIT"},
        ),
        "blob": lc.Format(
            "blob",
            writes=True,
            written=True,
            options={"max_length": lc.an_int(0), "min_length": lc.an_int(0)},
            reasons={"CHAR": True},
            constraints=frozenset({"max_length", "min_length"}),
            defaults=frozenset({"max_length"}),
            value_lengths=frozenset({"max_length", "min_length"}),
            value=lc.a_string(),
        ),
        "addr": lc.Format(
            "addr",
            options={"max_length": lc.an_int(0), "wide": lc.a_bool},
            reasons={"CHAR": True},
            constraints=frozenset({"max_length"}),
            defaults=frozenset({"max_length"}),
        ),
        "yes": lc.Format("yes", whether=True, options={"set": lc.strings()}, options_refused=True),
        "mark": lc.Format("mark", reads=False, writes=True, value=lc.a_string()),
    },
    marks=lambda case: ["upper"] if case.get("options", {}).get("allow_upper") else [],
)

if __name__ == "__main__":
    lc.main_check(SPEC, Path(__file__).resolve().parent.parent / "cases", None)
"""

SPEC_SPACE: dict = {"__file__": str(HERE / "check.py"), "__name__": "check"}
exec(compile(CHECK, "check.py", "exec"), SPEC_SPACE)
SPEC: lc.Spec = SPEC_SPACE["SPEC"]

E = "\U0001f600"  # beyond the BMP: one code point, two UTF-16 units, four octets

CASES: dict[str, list[dict]] = {
    "w": [
        {
            "id": "w.ok",
            "format": "word",
            "input": "abc",
            "accepted": {"w": "abc"},
            "written": "abc",
        },
        {
            "id": "w.long",
            "format": "word",
            "input": "abcdefghi",
            "refused": {"constraint": "max_length", "count": 9},
        },
        {
            "id": "w.astral",
            "format": "word",
            "input": E * 9,
            "refused": {"constraint": "max_length", "count": 9},
        },
        {
            "id": "w.astral-ok",
            "format": "word",
            "input": E * 5,
            "accepted": {"w": E * 5},
            "written": E * 5,
        },
        {
            "id": "w.octets",
            "format": "word",
            "octets": "e282" * 9,
            "refused": {"constraint": "max_length", "count": 9},
        },
        {
            "id": "w.surrogate-octets",
            "format": "word",
            "options": {"max_length": 2},
            "octets": "eda080",
            "refused": {"constraint": "max_length", "count": 3},
        },
        {
            "id": "w.min",
            "format": "word",
            "options": {"min_length": 4},
            "input": "abc",
            "refused": {"constraint": "min_length", "count": 3},
        },
        {
            "id": "w.exact",
            "format": "word",
            "options": {"length": 2},
            "input": "abc",
            "refused": {"constraint": "length", "count": 3},
        },
        {
            "id": "w.lone",
            "format": "word",
            "options": {"max_length": 1},
            "input": [97, 0xD800],
            "refused": {"constraint": "max_length", "count": 2},
        },
        {
            "id": "w.char",
            "format": "word",
            "input": "a!",
            "refused": {"reason": "CHAR", "index": 1},
        },
        {"id": "w.empty", "format": "word", "input": "", "refused": {"reason": "EMPTY"}},
        {"id": "w.limit", "format": "word", "input": "zzzz", "refused": {"reason": "LONG"}},
        {
            "id": "w.set",
            "format": "word",
            "options": {"set": ["x"]},
            "input": "abc",
            "refused": {"constraint": "set"},
        },
        {
            "id": "w.upper",
            "format": "word",
            "options": {"allow_upper": True},
            "input": "ABC",
            "accepted": {"w": "ABC"},
            "written": "ABC",
        },
        {
            "id": "w.exception",
            "format": "word",
            "options": {"max_length": 3},
            "input": "abc",
            "accepted": {"w": "abc"},
            "written": "abcd",
        },
        {
            "id": "w.empty-set",
            "format": "word",
            "options": {"set": []},
            "refused": {"options": True},
        },
        {
            "id": "w.digits",
            "format": "word",
            "options": {"max_digits": 2},
            "input": "a123",
            "refused": {"reason": "DIGIT", "index": 3},
        },
        {"id": "w.v-ok", "format": "word", "value": {"w": "abc"}, "written": "abc"},
        {
            "id": "w.v-plain",
            "format": "word",
            "options": {"allow_upper": True},
            "value": {"w": "ABC"},
            "written": "ABC",
        },
        {
            "id": "w.v-options",
            "format": "word",
            "options": {"max_length": 5},
            "value": {"w": "abc"},
            "written": "abc",
        },
        {
            "id": "w.v-unspellable",
            "format": "word",
            "value": {"w": "\u0007"},
            "refused": {"reason": "UNSPELLABLE"},
        },
        {"id": "w.v-same", "format": "word", "value": {"w": "aa"}, "refused": {"reason": "SAME"}},
        {"id": "w.v-read", "format": "word", "value": {"w": "a!"}, "refused": {"reason": "CHAR"}},
        {
            "id": "w.v-long",
            "format": "word",
            "options": {"max_length": 2},
            "value": {"w": "abc"},
            "refused": {"constraint": "max_length", "count": 3},
        },
        {
            "id": "w.v-digits",
            "format": "word",
            "options": {"max_digits": 2},
            "value": {"w": "a123"},
            "refused": {"reason": "DIGIT"},
        },
        {
            "id": "w.v-short",
            "format": "word",
            "options": {"min_length": 4},
            "value": {"w": "abc"},
            "refused": {"constraint": "min_length", "count": 3},
        },
        {
            "id": "w.v-exact",
            "format": "word",
            "options": {"length": 2},
            "value": {"w": "abc"},
            "refused": {"constraint": "length", "count": 3},
        },
        {
            "id": "w.v-set",
            "format": "word",
            "options": {"set": ["x"]},
            "value": {"w": "abc"},
            "refused": {"constraint": "set"},
        },
    ],
    "b": [
        {
            "id": "b.long",
            "format": "blob",
            "options": {"max_length": 2},
            "input": "AQID",
            "refused": {"constraint": "max_length", "count": 3},
        },
        {
            "id": "b.ok",
            "format": "blob",
            "options": {"max_length": 3},
            "input": "AQID",
            "accepted": "000102",
            "written": "AQID",
        },
        {"id": "b.v", "format": "blob", "value": "0001", "written": "AAE="},
        # Its text of four code points is within the bound, and its one octet is not.
        {
            "id": "b.short",
            "format": "blob",
            "options": {"min_length": 2},
            "input": "AA==",
            "refused": {"constraint": "min_length", "count": 1},
        },
        {
            "id": "b.v-long",
            "format": "blob",
            "options": {"max_length": 1},
            "value": "0001",
            "refused": {"constraint": "max_length", "count": 2},
        },
        {
            "id": "b.v-short",
            "format": "blob",
            "options": {"min_length": 3},
            "value": "0001",
            "refused": {"constraint": "min_length", "count": 2},
        },
    ],
    "a": [
        {"id": "a.plain-long", "format": "addr", "input": "xxxxxxxxxx", "accepted": "xxxxxxxxxx"},
        {
            "id": "a.wide-long",
            "format": "addr",
            "options": {"wide": True},
            "input": "xxxxxxxxx",
            "refused": {"constraint": "max_length", "count": 9},
        },
    ],
    "y": [
        {"id": "y.yes", "format": "yes", "input": "y", "accepted": True},
        {"id": "y.no", "format": "yes", "input": "n", "accepted": False},
        {
            "id": "y.empty-set",
            "format": "yes",
            "options": {"set": []},
            "refused": {"options": True},
        },
    ],
    "m": [
        {"id": "m.v", "format": "mark", "value": "x", "written": "x"},
    ],
}

ABOUT = {"w": "Words.", "b": "Blobs.", "a": "Addresses.", "y": "Answers.", "m": "Marks."}

DISPUTED = [
    {
        "id": "w.disputed",
        "format": "word",
        "input": "abd",
        "accepted": {"w": "abd"},
        "written": "abd",
        "dispute": "One side reads it, the other refuses it.",
    },
]

README = (
    """# Cases

The cases are written to version 3 of the case format.

"""
    + CONTRACT
    + """

## The families

| Family | Cases |
|---|---:|
| [`a`](a.json) | 2 |
| [`b`](b.json) | 6 |
| [`m`](m.json) | 1 |
| [`w`](w.json) | 28 |
| [`y`](y.json) | 3 |
| Total | 40 |

## The capabilities

| Capability | Cases |
|---|---:|
| `octets` | 2 |
| `lone_surrogates` | 1 |
| `UNSPELLABLE` | 1 |
| `SAME` | 1 |
| `write_options` | 8 |
| `upper` | 2 |
| `write_reasons` | 10 |
| `count` | 15 |

## The writer's reasons

| Reason | Of | What is wrong |
|---|---|---|
| `UNSPELLABLE` | `word` | a control character, which the form cannot write |
| `SAME` | `word` | two letters the same, which a read refuses too |

## The writer's options

| Option | Of |
|---|---|
| `allow_upper` | `word` |

## The choices

| Choice | Cases |
|---|---|
| A word of three letters | `w.ok` |

## The limits

| Refusal | Reads | What it holds | Bound |
|---|---|---|---|
| `LONG` | `word` | a word | 4 |

| `max_length` of | Default | Ceiling |
|---|---:|---:|
| `word`, `blob` | 8 | 64 |
| `addr`, with `wide` | 8 | 64 |

## The bounds of a run of digits

| Option | Of | Reason |
|---|---|---|
| `max_digits` | `word` | `DIGIT` |
"""
)


class Hub:
    """A hub of the fixture, written to a directory: its cases by family, its README, and files
    whose bytes a variant gives itself."""

    def __init__(self) -> None:
        self.cases = copy.deepcopy(CASES)
        self.about = dict(ABOUT)
        self.readme: str | None = README
        self.disputed = copy.deepcopy(DISPUTED)
        self.raw: dict[str, bytes] = {}
        self.directories: list[str] = []
        self.spec = SPEC

    def case(self, cid: str) -> dict:
        family = cid.split(".", 1)[0]
        return next(c for c in self.cases[family] if c["id"] == cid)

    def edit(self, old: str, new: str) -> None:
        assert self.readme is not None
        assert old in self.readme, old
        self.readme = self.readme.replace(old, new, 1)

    def write(self, root: Path) -> Path:
        cases_dir = root / "conformance" / "cases"
        if root.exists():
            shutil.rmtree(root)
        cases_dir.mkdir(parents=True)
        for family, cases in self.cases.items():
            text = lc.dump_family(family, self.about[family], cases)
            (cases_dir / f"{family}.json").write_bytes(text.encode("ascii"))
        for name, raw in self.raw.items():
            (cases_dir / name).write_bytes(raw)
        for name in self.directories:
            (cases_dir / name).mkdir()
        if self.readme is not None:
            (cases_dir / "README.md").write_bytes(self.readme.encode("utf-8"))
        disputed = root / "conformance" / "disputed"
        disputed.mkdir()
        (disputed / "w.json").write_text(lc.dump_family("w", "Disputed.", self.disputed), "ascii")
        return cases_dir


def check(hub: Hub, root: Path) -> tuple[list[str], list[str]]:
    faults: list[str] = []
    exceptions: list[str] = []
    lc.check_suite(hub.write(root), hub.spec, faults, exceptions)
    return faults, exceptions


def setting(cid: str, key: str, value) -> Callable[[Hub], None]:
    return lambda hub: hub.case(cid).__setitem__(key, value)


def refusing(cid: str, refused) -> Callable[[Hub], None]:
    return setting(cid, "refused", refused)


def dropping(cid: str, key: str) -> Callable[[Hub], None]:
    return lambda hub: hub.case(cid).pop(key)


def adding(case: dict) -> Callable[[Hub], None]:
    return lambda hub: hub.cases[case["id"].split(".")[0]].append(case)


def editing(old: str, new: str) -> Callable[[Hub], None]:
    return lambda hub: hub.edit(old, new)


def raw_family(name: str, text: str) -> Callable[[Hub], None]:
    def change(hub: Hub) -> None:
        hub.cases.pop(name.removesuffix(".json"), None)
        hub.raw[name] = text.encode("utf-8") if isinstance(text, str) else text

    return change


def first_line(family: str, hub: Hub) -> str:
    return lc.dump_family(family, hub.about[family], hub.cases[family])


def raw_edit(family: str, old: str, new: str) -> Callable[[Hub], None]:
    """The family's file as the contract lays it out, then ``old`` replaced in its text."""

    def change(hub: Hub) -> None:
        text = first_line(family, hub)
        assert old in text, old
        hub.raw[f"{family}.json"] = text.replace(old, new, 1).encode("utf-8")
        hub.cases.pop(family)

    return change


def two_units(hub: Hub) -> None:
    formats = dict(SPEC.formats)
    formats["word"] = dataclasses.replace(
        formats["word"], two_unit_lengths=frozenset({"max_length"})
    )
    hub.spec = lc.Spec(formats, SPEC.marks)


UNJUDGED = "which its write of a value judges"

# A text within a max_length of two units whose value, written out, broke it: refused, no count.
DIGITS_OUT = {
    "id": "w.digits-out",
    "format": "word",
    "options": {"max_length": 3},
    "input": "a1e",
    "refused": {"constraint": "max_length"},
}


# The same, within the default: a read again at the default is refused too, so a reader asks only
# its write of a text, which refuses as the read does, with no count.
DIGITS_DEFAULT = {
    "id": "w.digits-default",
    "format": "word",
    "input": "a1e",
    "refused": {"constraint": "max_length"},
}


def counting_twice(hub: Hub) -> None:
    """The fixture's word with a max_length of two units, and two cases of it refused with no
    count: one within a bound the case sets, one within the default."""
    two_units(hub)
    hub.cases["w"] += [copy.deepcopy(DIGITS_OUT), copy.deepcopy(DIGITS_DEFAULT)]
    hub.edit("| [`w`](w.json) | 28 |", "| [`w`](w.json) | 30 |")
    hub.edit("| Total | 40 |", "| Total | 42 |")


UNBROKEN_ROW = (
    "| `refuse_breaks` | `blob` | a write writes no line break, which is all it refuses |\n"
)
UNBROKEN = (
    "\n## The constraints no write breaks\n\n"
    "| Constraint | Of | Why no write of a value breaks it |\n|---|---|---|\n" + UNBROKEN_ROW
)


def unbreakable(hub: Hub) -> None:
    """The fixture's blob with a constraint of a read alone, which no write of a value can break,
    and the README's row that says so."""
    formats = dict(hub.spec.formats)
    blob = formats["blob"]
    formats["blob"] = dataclasses.replace(
        blob,
        options={**blob.options, "refuse_breaks": lc.a_bool},
        constraints=blob.constraints | {"refuse_breaks"},
    )
    hub.spec = lc.Spec(formats, hub.spec.marks)
    hub.readme += UNBROKEN


def writing_addr(hub: Hub) -> None:
    """The fixture's addr writes values, through value cases, while its reads hold no written."""
    replace_format("addr", writes=True)(hub)
    hub.cases["a"] += [
        {"id": "a.v", "format": "addr", "value": "xx", "written": "xx"},
        {
            "id": "a.v-long",
            "format": "addr",
            "options": {"max_length": 1},
            "value": "xx",
            "refused": {"constraint": "max_length", "count": 2},
        },
    ]
    for old, new in (
        ("| [`a`](a.json) | 2 |", "| [`a`](a.json) | 4 |"),
        ("| Total | 40 |", "| Total | 42 |"),
        ("| `count` | 15 |", "| `count` | 16 |"),
        ("| `write_options` | 8 |", "| `write_options` | 9 |"),
        ("| `write_reasons` | 10 |", "| `write_reasons` | 11 |"),
    ):
        hub.edit(old, new)


def num_write(value: int, options: dict) -> tuple:
    """The fixture's write of a whole number: refused for a step its text is no multiple of."""
    step = options.get("step")
    if step is not None and Fraction(value) % Fraction(step):
        return ("constraint", "step", None)
    return ("written", str(value))


EXACT_ROW = "| `step` | `num` |\n"
EXACT_SECTION = (
    "\n## The bounds of a text's exact value\n\n| Option | Of |\n|---|---|\n" + EXACT_ROW
)
NUM_CASES = [
    {"id": "n.ok", "format": "num", "input": "3", "accepted": 3, "written": "3"},
    # 4.5 is three steps of 1.5, and is read as 4, whose text is no multiple of the step.
    {
        "id": "n.round",
        "format": "num",
        "options": {"step": "1.5"},
        "input": "4.5",
        "accepted": 4,
        "written": "4",
    },
    {
        "id": "n.partner",
        "format": "num",
        "options": {"step": "1.5"},
        "input": "4",
        "refused": {"constraint": "step"},
    },
    # Its written is its input: it is no partner of its own, nor needs one.
    {
        "id": "n.exact",
        "format": "num",
        "options": {"step": "1.5"},
        "input": "3",
        "accepted": 3,
        "written": "3",
    },
    {"id": "n.v", "format": "num", "value": 3, "written": "3"},
    {
        "id": "n.v-step",
        "format": "num",
        "options": {"step": "1.5"},
        "value": 4,
        "refused": {"constraint": "step"},
    },
]


def rounding(hub: Hub, write=num_write) -> None:
    """A format that rounds the number it reads to a whole one, with a step that judges the
    text's exact value: a text of three steps is read as a value whose text is no multiple."""
    formats = dict(hub.spec.formats)
    formats["num"] = lc.Format(
        "num",
        writes=True,
        written=True,
        options={"step": lc.a_string()},
        reasons={"CHAR": True},
        constraints=frozenset({"step"}),
        value=lc.an_int(0),
        write=write,
        exact_bounds=frozenset({"step"}),
    )
    hub.spec = lc.Spec(formats, hub.spec.marks)
    hub.cases["n"] = copy.deepcopy(NUM_CASES)
    hub.about["n"] = "Whole numbers, rounded."
    for old, new in (
        ("| [`m`](m.json) | 1 |", "| [`m`](m.json) | 1 |\n| [`n`](n.json) | 6 |"),
        ("| Total | 40 |", "| Total | 46 |"),
        ("| `write_options` | 8 |", "| `write_options` | 9 |"),
        ("| `write_reasons` | 10 |", "| `write_reasons` | 11 |"),
    ):
        hub.edit(old, new)
    hub.readme += EXACT_SECTION


def partner_elsewhere(hub: Hub) -> None:
    """The partner of n.round moved to a format of the same options and reads, which is no num."""
    formats = dict(hub.spec.formats)
    formats["other"] = dataclasses.replace(formats["num"], name="other")
    hub.spec = lc.Spec(formats, hub.spec.marks)
    hub.case("n.partner")["format"] = "other"


def replace_format(name: str, **changes) -> Callable[[Hub], None]:
    def change(hub: Hub) -> None:
        formats = dict(hub.spec.formats)
        formats[name] = dataclasses.replace(formats[name], **changes)
        hub.spec = lc.Spec(formats, hub.spec.marks)

    return change


def irregular(hub: Hub) -> None:
    hub.directories.append("z.json")


def both(*changes: Callable[[Hub], None]) -> Callable[[Hub], None]:
    def change(hub: Hub) -> None:
        for one in changes:
            one(hub)

    return change


D_ROW = "| `max_digits` | `word` | `DIGIT` |"
W_ROW = "| `UNSPELLABLE` | `word` | a control character, which the form cannot write |\n"
O_ROW = "| `allow_upper` | `word` |\n"
O_TABLE = "| Option | Of |\n|---|---|\n" + O_ROW
VERSION_LINE = "The cases are written to version 3 of the case format.\n"


def word_write(value: dict, options: dict) -> tuple:
    """The fixture hub's own means of a write of a word: a writer's reason first, then the lengths,
    then what a read of the text refuses, then the set."""
    w = value["w"]
    if any(ord(c) < 0x20 for c in w):
        return ("reason", "UNSPELLABLE")
    if any(a == b for a, b in itertools.pairwise(w)):
        return ("reason", "SAME")
    n = len(w)
    for name, broken in (
        ("max_length", n > options.get("max_length", n)),
        ("min_length", n < options.get("min_length", n)),
        ("length", n != options.get("length", n)),
    ):
        if broken:
            return ("constraint", name, n)
    letters = "abcdefghijklmnopqrstuvwxyz"
    if options.get("allow_upper"):
        letters += letters.upper()
    run = 0
    for c in w:
        run = run + 1 if c.isdigit() else 0
        if not c.isdigit() and c not in letters:
            return ("reason", "CHAR")
        if run > options.get("max_digits", run):
            return ("reason", "DIGIT")
    if "set" in options and w not in options["set"]:
        return ("constraint", "set", None)
    return ("written", w)


WRITING = replace_format("word", write=word_write)


def former(**fields) -> str:
    """What the tool says to a check.py that passes ``fields`` to a Format."""
    try:
        lc.Format("word", **fields)
    except SystemExit as e:
        return str(e)
    return "no exit"


def raising(error: BaseException) -> Callable:
    def write(value, options):
        raise error

    return write


# Each wrong variant: a change to the right hub, and a part of the fault the checker must report.
WRONG: list[tuple[str, Callable[[Hub], None], str]] = [
    (
        "a hub's write that raises what the checker did not foresee",
        replace_format("word", write=raising(IndexError("list index out of range"))),
        "w: case w.v-ok: the hub's write cannot judge the value: IndexError: list index out of"
        " range",
    ),
    (
        "a hub's write that exits",
        replace_format("word", write=raising(SystemExit("stopped"))),
        "w: case w.v-ok: the hub's write cannot judge the value: SystemExit: stopped",
    ),
    (
        "a refusal that is no object, in a format with a write",
        both(WRITING, refusing("w.v-read", [])),
        "w: case w.v-read: refused is no object",
    ),
    (
        "a value written that the hub's write refuses",
        both(WRITING, setting("w.v-ok", "value", {"w": "a!"})),
        "w: case w.v-ok: written, where the hub's write refuses for the reason CHAR",
    ),
    (
        "a value refused that the hub's write writes",
        both(WRITING, setting("w.v-read", "value", {"w": "ab"})),
        "w: case w.v-read: refused for the reason CHAR, where the hub's write writes 'ab'",
    ),
    (
        "a value refused for another reason than the hub's write",
        both(WRITING, refusing("w.v-read", {"reason": "SAME"})),
        "w: case w.v-read: refused for the reason SAME, where the hub's write refuses for the"
        " reason CHAR",
    ),
    (
        "a value refused for a reason where the hub's write gives a constraint",
        both(WRITING, refusing("w.v-long", {"reason": "CHAR"})),
        "w: case w.v-long: refused for the reason CHAR, where the hub's write refuses for the"
        " constraint max_length",
    ),
    (
        "a value written another text than the hub's write",
        both(WRITING, setting("w.v-ok", "written", "abd")),
        "w: case w.v-ok: written 'abd', where the hub's write writes 'abc'",
    ),
    (
        "a value refused with another count than the hub's write",
        both(WRITING, refusing("w.v-long", {"constraint": "max_length", "count": 4})),
        "w: case w.v-long: the count 4, where the hub's write counts 3",
    ),
    (
        "a hub's write that answers no answer",
        replace_format("word", write=lambda v, o: ("written",)),
        "the hub's write answers ('written',), which is no answer",
    ),
    (
        "a hub's write that counts what is no length",
        replace_format("word", write=lambda v, o: ("constraint", "set", 3)),
        "the hub's write answers ('constraint', 'set', 3), a count only of a length",
    ),
    (
        "a hub's write that cannot judge a value",
        replace_format("word", write=lambda v, o: ("written", v["nope"])),
        "the hub's write cannot judge the value: KeyError: 'nope'",
    ),
    # A file
    (
        "a byte order mark",
        lambda h: (
            h.raw.__setitem__("w.json", b"\xef\xbb\xbf" + first_line("w", h).encode())
            or h.cases.pop("w")
        ),
        "a byte order mark",
    ),
    (
        "a byte beyond ASCII",
        raw_edit("w", "Words.", "W\u00e9rds."),
        "a byte that is not printable ASCII",
    ),
    ("NaN", raw_edit("w", '"count": 9}', '"count": NaN}'), "not JSON the suite admits"),
    (
        "a key twice",
        raw_edit(
            "w",
            '"format": "word", "input": "abc"',
            '"format": "word", "format": "word", "input": "abc"',
        ),
        "a key appears twice",
    ),
    (
        "the file's keys out of order",
        raw_edit("w", '{"family": "w", "about": "Words.",', '{"about": "Words.", "family": "w",'),
        "not an object of exactly",
    ),
    (
        "a family not its file's name",
        raw_edit("w", '"family": "w"', '"family": "x"'),
        "the family is 'x'",
    ),
    (
        "a family's name not lower case",
        raw_family("X_y.json", '{"family": "X_y", "about": "Xs.", "cases": [\n]}\n'),
        "a family's name is lower-case",
    ),
    (
        "about no sentence",
        raw_edit("w", '"about": "Words."', '"about": "Words"'),
        "about is no sentence",
    ),
    (
        "cases no array",
        raw_family("x.json", '{"family": "x", "about": "X.", "cases": {}}\n'),
        "cases is no array",
    ),
    (
        "an id twice",
        adding(
            {
                "id": "w.ok",
                "format": "word",
                "input": "abd",
                "accepted": {"w": "abd"},
                "written": "abd",
            }
        ),
        "the id w.ok is also in",
    ),
    (
        "a space too many",
        raw_edit("w", '"format": "word"', '"format":  "word"'),
        "not laid out as the contract lays a file out",
    ),
    ("a directory named as a file", irregular, "named as a file of the suite, and no regular file"),
    # A case
    ("null", setting("w.ok", "accepted", {"w": None}), "accepted.w: null"),
    (
        "an integer beyond 2^53 - 1",
        refusing("w.long", {"constraint": "max_length", "count": 2**60}),
        "an integer beyond 2^53 - 1",
    ),
    (
        "a float",
        refusing("w.long", {"constraint": "max_length", "count": 9.0}),
        "a number that is no integer",
    ),
    (
        "a case no object",
        raw_edit("m", '{"id": "m.v", "format": "mark", "value": "x", "written": "x"}', "[1]"),
        "m: case ?: not an object",
    ),
    (
        "an unknown key",
        raw_edit("w", '"written": "abc"}', '"written": "abc", "extra": 1}'),
        "unknown keys ['extra']",
    ),
    (
        "keys out of order",
        raw_edit("w", '{"id": "w.ok", "format": "word"', '{"format": "word", "id": "w.ok"'),
        "not in the contract's order",
    ),
    ("a disputed case with no dispute", lambda h: h.disputed[0].pop("dispute"), "no dispute"),
    (
        "an id of another family",
        setting("w.ok", "id", "x.ok"),
        "the id is no string of the form w.NAME",
    ),
    ("an unknown format", setting("w.ok", "format", "nope"), "the format 'nope' is not the hub's"),
    (
        "empty options",
        setting("w.ok", "options", {}),
        "options is no object of at least one option",
    ),
    ("an unknown option", setting("w.ok", "options", {"nope": 1}), "word has no option 'nope'"),
    (
        "an option's value wrong",
        setting("w.min", "options", {"min_length": -1}),
        "the option min_length is",
    ),
    ("two subjects", setting("w.ok", "value", {"w": "abc"}), "of which at most one is allowed"),
    (
        "no subject, no refused options",
        lambda h: h.case("w.empty-set").__setitem__("refused", {"constraint": "set"}),
        "a case of no subject holds options and refused options",
    ),
    (
        "options refused where none are",
        adding(
            {
                "id": "b.empty",
                "format": "blob",
                "options": {"max_length": 1},
                "refused": {"options": True},
            }
        ),
        "blob refuses no options",
    ),
    (
        "a text of a format that reads none",
        adding({"id": "m.input", "format": "mark", "input": "x", "refused": {"options": True}}),
        "mark reads no text",
    ),
    (
        "an input of no lone surrogate as an array",
        setting("w.char", "input", [97, 33]),
        "the input is",
    ),
    (
        "octets of a format that reads none",
        adding(
            {
                "id": "b.octets",
                "format": "blob",
                "octets": "ff",
                "refused": {"reason": "CHAR", "index": 0},
            }
        ),
        "blob reads no octets",
    ),
    (
        "octets upper case",
        setting("w.octets", "octets", "E282" * 9),
        "octets is no lower-case base16 octets",
    ),
    (
        "octets that are UTF-8",
        setting("w.octets", "octets", "61" * 9),
        "octets that are UTF-8 of a text",
    ),
    (
        "a value of a format that writes none",
        adding({"id": "a.value", "format": "addr", "value": "x", "written": "x"}),
        "addr writes no value",
    ),
    (
        "a value of the wrong shape",
        setting("w.v-ok", "value", {"x": "abc"}),
        "the value is an object with unknown keys",
    ),
    (
        "a value accepted",
        lambda h: h.case("w.v-ok").__setitem__("accepted", {"w": "abc"}),
        "a value with ['accepted', 'written']",
    ),
    (
        "an input refused and accepted",
        setting("w.char", "accepted", {"w": "a!"}),
        "not one of [['refused'], ['accepted', 'written']]",
    ),
    (
        "a whether refused for a reason",
        adding(
            {
                "id": "y.reason",
                "format": "yes",
                "input": "q",
                "refused": {"reason": "CHAR", "index": 0},
            }
        ),
        "yes answers whether, and refuses nothing but options",
    ),
    ("a whether accepted no boolean", setting("y.yes", "accepted", "y"), "accepted is no boolean"),
    (
        "an accepted value of the wrong shape",
        setting("w.ok", "accepted", "abc"),
        "the accepted value is no object",
    ),
    (
        "written of no lone surrogate as an array",
        setting("w.ok", "written", [97, 98, 99]),
        "written is",
    ),
    (
        "a string of a value holding a lone surrogate",
        setting("w.v-ok", "value", {"w": "a\ud800"}),
        "value.w: a string holding a lone surrogate",
    ),
    (
        "an array of a value holding a surrogate pair",
        setting("w.v-ok", "value", {"w": [97, 0xD83D, 0xDE00, 0xD800]}),
        "value.w: an array holding a high surrogate directly before a low one",
    ),
    # A refusal
    ("refused no object", refusing("w.char", "CHAR"), "refused is no object"),
    ("refused empty", refusing("w.char", {}), "refused is no object"),
    (
        "a count before its constraint",
        raw_edit(
            "w",
            '"constraint": "max_length", "count": 9}',
            '"count": 9, "constraint": "max_length"}',
        ),
        "not the contract's keys in order",
    ),
    (
        "a count beside a reason",
        refusing("w.char", {"reason": "CHAR", "index": 1, "count": 2}),
        "a reason beside ['count']",
    ),
    (
        "a reason and a constraint",
        refusing("w.long", {"reason": "CHAR", "constraint": "max_length", "count": 9}),
        "a reason beside ['constraint', 'count']",
    ),
    (
        "an unknown reason of a value",
        refusing("w.v-unspellable", {"reason": "NOPE"}),
        "word has no reason 'NOPE' of a read or a writer's",
    ),
    (
        "a writer's reason beside input",
        refusing("w.char", {"reason": "UNSPELLABLE", "index": 1}),
        "UNSPELLABLE is a writer's reason of word, never a read's",
    ),
    (
        "a writer's reason beside octets",
        refusing("w.octets", {"reason": "UNSPELLABLE"}),
        "UNSPELLABLE is a writer's reason of word, never a read's",
    ),
    (
        "an unknown reason of a read",
        refusing("w.char", {"reason": "NOPE", "index": 1}),
        "word has no reason 'NOPE' of a read",
    ),
    (
        "a value's refusal with an index",
        refusing("w.v-read", {"reason": "CHAR", "index": 1}),
        "a value's refusal names an index",
    ),
    (
        "a writer's reason with an index",
        refusing("w.v-unspellable", {"reason": "UNSPELLABLE", "index": 0}),
        "a value's refusal names an index",
    ),
    (
        "a reason with no index where it names one",
        refusing("w.char", {"reason": "CHAR"}),
        "the reason CHAR names an index",
    ),
    (
        "a reason with an index where it names none",
        refusing("w.empty", {"reason": "EMPTY", "index": 0}),
        "the reason EMPTY names no index",
    ),
    (
        "an index past the text",
        refusing("w.char", {"reason": "CHAR", "index": 3}),
        "the index 3 is no index into the text judged",
    ),
    (
        "an index into octets past them",
        refusing("w.octets", {"reason": "CHAR", "index": 19}),
        "the index 19 is no index into the text judged",
    ),
    (
        "a constraint beside options",
        refusing("w.set", {"constraint": "set", "options": True}),
        "a constraint beside other keys",
    ),
    (
        "a length's refusal with no count",
        refusing("w.long", {"constraint": "max_length"}),
        "a refusal for max_length, a length, that holds no count",
    ),
    (
        "a value's length refusal with no count",
        refusing("w.v-long", {"constraint": "max_length"}),
        "a refusal for max_length, a length, that holds no count",
    ),
    (
        "a count beside a constraint of no length",
        refusing("w.set", {"constraint": "set", "count": 3}),
        "a count beside 'set', which bounds no length",
    ),
    (
        "a count negative",
        refusing("w.long", {"constraint": "max_length", "count": -1}),
        "the count -1 is no integer of zero or more",
    ),
    (
        "a count a string",
        refusing("w.long", {"constraint": "max_length", "count": "9"}),
        "the count '9' is no integer of zero or more",
    ),
    (
        "a count a boolean",
        refusing("w.long", {"constraint": "max_length", "count": True}),
        "the count True is no integer of zero or more",
    ),
    (
        "an unknown constraint",
        refusing("w.set", {"constraint": "nope"}),
        "word has no constraint 'nope'",
    ),
    (
        "an unknown constraint and a bad count both",
        refusing("w.set", {"constraint": "nope", "count": "x"}),
        "word has no constraint 'nope'",
    ),
    (
        "a constraint unset with no default",
        dropping("w.min", "options"),
        "the constraint min_length is no option of it",
    ),
    (
        "refused holds none of the three",
        refusing("w.char", {"options": False}),
        "refused holds none of reason, constraint and options",
    ),
    (
        "options refused beside a subject",
        refusing("w.char", {"options": True}),
        "options refused, in a case with a subject",
    ),
    # Lengths
    (
        "a count of the default bound",
        refusing("w.long", {"constraint": "max_length", "count": 8}),
        "the count 8 does not break the max_length of 8",
    ),
    (
        "a min_length count not breaking",
        refusing("w.min", {"constraint": "min_length", "count": 4}),
        "the count 4 does not break the min_length of 4",
    ),
    (
        "a length count of its bound",
        refusing("w.exact", {"constraint": "length", "count": 2}),
        "the count 2 does not break the length of 2",
    ),
    (
        "a value's count not breaking",
        refusing("w.v-long", {"constraint": "max_length", "count": 2}),
        "the count 2 does not break the max_length of 2",
    ),
    (
        "a value length's count not breaking",
        refusing("b.long", {"constraint": "max_length", "count": 2}),
        "the count 2 does not break the max_length of 2",
    ),
    (
        "a count off by one",
        refusing("w.long", {"constraint": "max_length", "count": 10}),
        "the count 10 is not the text's 9 code points",
    ),
    (
        "a count in UTF-16 units",
        refusing("w.astral", {"constraint": "max_length", "count": 18}),
        "the count 18 is not the text's 9 code points",
    ),
    (
        "a count in octets",
        refusing("w.astral", {"constraint": "max_length", "count": 36}),
        "the count 36 is not the text's 9 code points",
    ),
    (
        "octets counted as octets",
        refusing("w.octets", {"constraint": "max_length", "count": 18}),
        "the count 18 is not the text's 9 code points",
    ),
    (
        "an encoded surrogate counted one",
        refusing("w.surrogate-octets", {"constraint": "max_length", "count": 1}),
        "the count 1 does not break",
    ),
    (
        "a lone surrogate counted as two",
        refusing("w.lone", {"constraint": "max_length", "count": 3}),
        "the count 3 is not the text's 2 code points",
    ),
    (
        "an accepted text past the default",
        adding(
            {
                "id": "w.accepted-long",
                "format": "word",
                "input": "abcdefghi",
                "accepted": {"w": "abcdefghi"},
                "written": "abcdefghi",
            }
        ),
        "an accepted text of 9 code points breaks its max_length",
    ),
    (
        "an accepted text past a qualified default",
        adding(
            {
                "id": "a.wide-accepted",
                "format": "addr",
                "options": {"wide": True},
                "input": "xxxxxxxxx",
                "accepted": "xxxxxxxxx",
            }
        ),
        "an accepted text of 9 code points breaks its max_length",
    ),
    (
        "an accepted text under its min_length",
        adding(
            {
                "id": "w.accepted-min",
                "format": "word",
                "options": {"min_length": 5},
                "input": "abc",
                "accepted": {"w": "abc"},
                "written": "abc",
            }
        ),
        "breaks its min_length",
    ),
    (
        "an accepted text off its length",
        adding(
            {
                "id": "w.accepted-length",
                "format": "word",
                "options": {"length": 2},
                "input": "abc",
                "accepted": {"w": "abc"},
                "written": "abc",
            }
        ),
        "breaks its length",
    ),
    (
        "accepted octets past their bound",
        adding(
            {
                "id": "w.accepted-octets",
                "format": "word",
                "options": {"max_length": 2},
                "octets": "e282e282e282",
                "accepted": {"w": "x"},
                "written": "x",
            }
        ),
        "an accepted text of 3 code points breaks its max_length",
    ),
    (
        "a value's written past its bound",
        setting("w.v-options", "options", {"max_length": 2}),
        "the value's written breaks its max_length, so its write is refused",
    ),
    (
        "a value's written past the default",
        setting("w.v-ok", "written", "abcdefghij"),
        "the value's written breaks its max_length",
    ),
    (
        "a value's written under its min_length",
        setting("w.v-options", "options", {"min_length": 4}),
        "the value's written breaks its min_length",
    ),
    (
        "a count beside a length of two units that the text is within",
        both(counting_twice, refusing("w.digits-out", {"constraint": "max_length", "count": 3})),
        "w: case w.digits-out: a count beside max_length, whose text of 3 code points is within its"
        " bound of 3: the value written out broke it, and the refusal holds none",
    ),
    (
        "no count where the text breaks a length of two units",
        both(counting_twice, refusing("w.long", {"constraint": "max_length"})),
        "w: case w.long: a refusal for max_length, a length, that holds no count",
    ),
    (
        "a write refused for a length of two units with no count",
        both(counting_twice, refusing("w.v-long", {"constraint": "max_length"})),
        "w: case w.v-long: a refusal for max_length, a length, that holds no count",
    ),
    (
        "a text's count of a length of two units that is not its code points",
        both(counting_twice, refusing("w.long", {"constraint": "max_length", "count": 10})),
        "w: case w.long: the count 10 is not the text's 9 code points",
    ),
    (
        "a write's count of a length of two units that does not break it",
        both(counting_twice, refusing("w.v-long", {"constraint": "max_length", "count": 2})),
        "w: case w.v-long: the count 2 does not break the max_length of 2",
    ),
    (
        "an accepted text past a length of two units",
        both(counting_twice, setting("w.exception", "options", {"max_length": 2})),
        "w: case w.exception: an accepted text of 3 code points breaks its max_length",
    ),
    (
        "a value's written past a length of two units",
        both(counting_twice, setting("w.v-options", "options", {"max_length": 2})),
        "w: case w.v-options: the value's written breaks its max_length",
    ),
    (
        "a constraint of a format that writes a value with no value case refused for it",
        lambda hub: hub.cases["w"].remove(hub.case("w.v-set")),
        "word: no `value` case is refused for set, which its write of a value judges",
    ),
    (
        "a value-length constraint with no value case refused for it",
        lambda hub: hub.cases["b"].remove(hub.case("b.v-short")),
        "blob: no `value` case is refused for min_length, which its write of a value judges",
    ),
    (
        "b.short's text within its min_length, were that a length of two units",
        both(two_units, replace_format("blob", two_unit_lengths=frozenset({"min_length"}))),
        "b: case b.short: a count beside min_length, whose text of 4 code points is within its",
    ),
    (
        "a constraint no write breaks with no row",
        both(unbreakable, editing(UNBROKEN_ROW, "")),
        "blob: no `value` case is refused for refuse_breaks, which its write of a value judges",
    ),
    (
        "a value refused for a constraint no write breaks",
        both(
            unbreakable,
            adding(
                {
                    "id": "b.v-breaks",
                    "format": "blob",
                    "options": {"refuse_breaks": True},
                    "value": "0001",
                    "refused": {"constraint": "refuse_breaks"},
                }
            ),
        ),
        "README.md: a value of blob is refused for refuse_breaks, which its row of",
    ),
    (
        "a constraint no write breaks that is no constraint of the format",
        both(unbreakable, editing(UNBROKEN_ROW, "| `allow_upper` | `blob` | x |\n")),
        "README.md: allow_upper is no constraint of blob",
    ),
    (
        "a constraint no write breaks of a format that writes no value",
        both(unbreakable, editing(UNBROKEN_ROW, "| `max_length` | `addr` | x |\n")),
        "README.md: addr writes no value, so no row of",
    ),
    (
        "a constraint no write breaks of no format",
        both(unbreakable, editing(UNBROKEN_ROW, "| `refuse_breaks` | `nope` | x |\n")),
        "README.md: refuse_breaks no write breaks is of nope, no format",
    ),
    (
        "a constraint no write breaks of a row that names no format",
        both(unbreakable, editing(UNBROKEN_ROW, "| `refuse_breaks` | none | x |\n")),
        "README.md: the row of refuse_breaks under",
    ),
    (
        "a constraint no write breaks in a table with no cell of why",
        both(
            unbreakable,
            editing(
                "| Constraint | Of | Why no write of a value breaks it |\n|---|---|---|\n"
                + UNBROKEN_ROW,
                "| Constraint | Of |\n|---|---|\n| `refuse_breaks` | `blob` |\n",
            ),
        ),
        "README.md: the row of refuse_breaks under '## The constraints no write breaks' has no"
        " cell that says why",
    ),
    (
        "the constraints no write breaks given twice",
        both(unbreakable, lambda hub: setattr(hub, "readme", hub.readme + UNBROKEN)),
        "README.md: ## The constraints no write breaks is given 2 times",
    ),
    (
        "a constraint no write breaks with two rows",
        both(unbreakable, editing(UNBROKEN_ROW, UNBROKEN_ROW + UNBROKEN_ROW)),
        "README.md: refuse_breaks has two rows under",
    ),
    (
        "a constraint no write breaks of a format named twice",
        both(unbreakable, editing(UNBROKEN_ROW, "| `refuse_breaks` | `blob`, `blob` | x |\n")),
        "README.md: blob is named twice in the row of refuse_breaks under",
    ),
    (
        "the constraints no write breaks with a table of no row",
        both(unbreakable, editing(UNBROKEN_ROW, "")),
        "README.md: ## The constraints no write breaks has a table of no row",
    ),
    (
        "a constraint no write breaks that says not why",
        both(unbreakable, editing(UNBROKEN_ROW, "| `refuse_breaks` | `blob` | |\n")),
        "says not why",
    ),
    (
        "a row of the constraints no write breaks that names none",
        both(unbreakable, editing(UNBROKEN_ROW, "| none | `blob` | x |\n")),
        "names no one constraint",
    ),
    (
        "the constraints no write breaks with no table",
        both(
            unbreakable,
            editing("| Constraint | Of | Why no write of a value breaks it |\n|---|---|---|\n", ""),
        ),
        "README.md: ## The constraints no write breaks has no table of constraints",
    ),
    (
        "an accepted read of a format whose reads hold no written, holding one",
        both(writing_addr, setting("a.plain-long", "written", "xxxxxxxxxx")),
        "case a.plain-long:",
    ),
    (
        "a case refused for a step of an exact value with no partner",
        both(rounding, lambda hub: hub.cases["n"].remove(hub.case("n.partner"))),
        "case n.round: its value's write is refused for step, and no case reads its written '4'",
    ),
    (
        "a partner under other options",
        both(rounding, setting("n.partner", "options", {"step": "0.75"})),
        "case n.round: its value's write is refused for step, and no case reads its written '4'",
    ),
    (
        "a partner refused for another",
        both(rounding, refusing("n.partner", {"reason": "CHAR", "index": 0})),
        "case n.round: its value's write is refused for step, and no case reads its written '4'",
    ),
    (
        "a partner refused for another constraint",
        both(
            rounding,
            lambda hub: replace_format(
                "num",
                options={**hub.spec.formats["num"].options, "min": lc.a_string()},
                constraints=frozenset({"step", "min"}),
            )(hub),
            refusing("n.partner", {"constraint": "min"}),
        ),
        "case n.round: its value's write is refused for step, and no case reads its written '4'",
    ),
    (
        "a partner that is accepted",
        both(
            rounding,
            lambda hub: hub.case("n.partner").pop("refused"),
            setting("n.partner", "accepted", 4),
            setting("n.partner", "written", "4"),
        ),
        "case n.round: its value's write is refused for step, and no case reads its written '4'",
    ),
    (
        "a partner of another format",
        both(rounding, partner_elsewhere),
        "case n.round: its value's write is refused for step, and no case reads its written '4'",
    ),
    (
        "a bound of an exact value with a default",
        both(rounding, replace_format("num", defaults=frozenset({"step"}))),
        "num: step judges a text's exact value, and such a bound has no default",
    ),
    (
        "the bounds of an exact value given twice",
        both(rounding, editing(EXACT_ROW, EXACT_ROW + EXACT_SECTION)),
        "README.md: ## The bounds of a text's exact value is given 2 times",
    ),
    (
        "a bound of an exact value with two rows",
        both(rounding, editing(EXACT_ROW, EXACT_ROW + EXACT_ROW)),
        "README.md: step has two rows under",
    ),
    (
        "a bound of an exact value of a format named twice",
        both(rounding, editing(EXACT_ROW, "| `step` | `num`, `num` |\n")),
        "README.md: num is named twice in the row of step under",
    ),
    (
        "the bounds of an exact value with a table of no row",
        both(rounding, editing(EXACT_ROW, "")),
        "README.md: ## The bounds of a text's exact value has a table of no row",
    ),
    (
        "a bound of an exact value with no row",
        both(rounding, editing(EXACT_ROW, "")),
        'README.md: no row of "## The bounds of a text\'s exact value" for step of num',
    ),
    (
        "a bound of an exact value with no section",
        both(
            rounding,
            editing(
                "\n## The bounds of a text's exact value\n\n| Option | Of |\n|---|---|\n"
                + EXACT_ROW,
                "",
            ),
        ),
        'README.md: no section "## The bounds of a text\'s exact value"',
    ),
    (
        "a bound of an exact value check.py does not name",
        both(rounding, editing(EXACT_ROW, EXACT_ROW + "| `max_length` | `word` |\n")),
        "README.md: max_length of word judges no text's exact value in check.py",
    ),
    (
        "a bound of an exact value of no format",
        both(rounding, editing(EXACT_ROW, EXACT_ROW + "| `step` | `nope` |\n")),
        "README.md: the bound step is of nope, no format",
    ),
    (
        "a bound of an exact value of a row that names no option",
        both(rounding, editing(EXACT_ROW, EXACT_ROW + "| none | `num` |\n")),
        "names no option",
    ),
    (
        "a bound of an exact value of a row that names no format",
        both(rounding, editing(EXACT_ROW, EXACT_ROW + "| `step` | none |\n")),
        "README.md: the bound of a text's exact value step is of no format",
    ),
    (
        "the bounds of an exact value with no table",
        both(rounding, editing("| Option | Of |\n|---|---|\n" + EXACT_ROW, "")),
        "README.md: ## The bounds of a text's exact value has no table of options",
    ),
    (
        "a hub's write that cannot judge a value read",
        both(rounding, replace_format("num", write=raising)),
        "case n.round: the hub's write cannot judge the value read",
    ),
    (
        "a refusal with no count where no length counts two units",
        both(adding(DIGITS_OUT), editing("| [`w`](w.json) | 28 |", "| [`w`](w.json) | 29 |")),
        "w: case w.digits-out: a refusal for max_length, a length, that holds no count",
    ),
    # The README
    ("no README", lambda h: setattr(h, "readme", None), "README.md: missing"),
    (
        "a carriage return",
        lambda h: setattr(h, "readme", h.readme.replace("\n", "\r\n")),
        "a carriage return",
    ),
    (
        "no version line",
        editing("The cases are written to version 3 of the case format.\n", ""),
        "no one line before the contract stating the format's version",
    ),
    (
        "two version lines",
        editing(
            VERSION_LINE,
            VERSION_LINE + VERSION_LINE,
        ),
        "no one line before the contract",
    ),
    (
        "the version line in the contract",
        both(
            editing("The cases are written to version 3 of the case format.\n\n<!--", "<!--"),
            editing(lc.BEGIN + "\n", lc.BEGIN + "\n" + VERSION_LINE),
        ),
        "no one line before the contract",
    ),
    (
        "version 2",
        editing("version 3 of", "version 2 of"),
        "the cases are written to version 2, not 3",
    ),
    ("version 03", editing("version 3 of", "version 03 of"), "no one line before the contract"),
    (
        "a family's row links another file",
        editing("| [`a`](a.json) |", "| [`a`](b.json) |"),
        "the row for a links b.json",
    ),
    ("no family's row", editing("| [`a`](a.json) | 2 |\n", ""), "no row for a.json"),
    (
        "a family's row with no file",
        editing("| Total |", "| [`z`](z.json) | 1 |\n| Total |"),
        "a row for z, which has no file",
    ),
    (
        "a family's count wrong",
        editing("| [`a`](a.json) | 2 |", "| [`a`](a.json) | 3 |"),
        "a has 2 cases, not 3",
    ),
    (
        "the total wrong",
        editing("| Total | 40 |", "| Total | 41 |"),
        "the total is 40 cases, not 41",
    ),
    (
        "a choice naming no case",
        editing("| A word of three letters | `w.ok` |", "| A word of three letters | none |"),
        "names no case",
    ),
    (
        "a choice naming no case of the suite",
        editing("`w.ok` |\n\n## The limits", "`w.nope` |\n\n## The limits"),
        "names w.nope, not in the suite",
    ),
    (
        "a capability with no row",
        editing("| `lone_surrogates` | 1 |\n", ""),
        "no row for the capability lone_surrogates",
    ),
    (
        "a capability's row no case marks",
        editing("| `count` | 15 |", "| `count` | 15 |\n| `nope` | 1 |"),
        "a row for the capability nope, which no case marks",
    ),
    (
        "a capability's count wrong",
        editing("| `write_options` | 8 |", "| `write_options` | 9 |"),
        "write_options marks 8 cases, not 9",
    ),
    (
        "the count's row wrong",
        editing("| `count` | 15 |", "| `count` | 14 |"),
        "count marks 15 cases, not 14",
    ),
    (
        "the write_reasons row missing",
        editing("| `write_reasons` | 10 |\n", ""),
        "no row for the capability write_reasons",
    ),
    (
        "an option outside the writer's options",
        replace_format("word", plain_write_options=frozenset()),
        "write_options marks 9 cases, not 8",
    ),
    (
        "a read's reason of a value counted",
        editing("| `count` | 15 |", "| `count` | 15 |\n| `CHAR` | 1 |"),
        "a row for the capability CHAR, which no case marks",
    ),
    (
        "a refusal holding a value",
        raw_edit(
            "w",
            '"refused": {"reason": "CHAR", "index": 1}',
            '"refused": {"reason": "CHAR", "index": 1, "value": "a"}',
        ),
        "refused holds ['value'], no key of a refusal",
    ),
    (
        "a no case row that a case states",
        editing(W_ROW, "| `UNSPELLABLE` | `word` | no case: a control character |\n"),
        "a value of word is refused for UNSPELLABLE, whose row says no case states it",
    ),
    (
        "a writer's reason with no case and no mark",
        lambda h: h.cases["w"].remove(h.case("w.v-unspellable")),
        "no value of word is refused for UNSPELLABLE",
    ),
    (
        "the words no case elsewhere in the cell",
        both(
            lambda h: h.cases["w"].remove(h.case("w.v-unspellable")),
            editing(W_ROW, "| `UNSPELLABLE` | `word` | a control character; no case: none |\n"),
        ),
        "no value of word is refused for UNSPELLABLE",
    ),
    (
        "no cases in place of the mark",
        both(
            lambda h: h.cases["w"].remove(h.case("w.v-unspellable")),
            editing(W_ROW, "| `UNSPELLABLE` | `word` | no cases: a value no file can hold |\n"),
        ),
        "the row of the writer's reason UNSPELLABLE begins 'no cases:', not 'no case:'",
    ),
    (
        "the mark with nothing after it",
        both(
            lambda h: h.cases["w"].remove(h.case("w.v-unspellable")),
            editing(W_ROW, "| `UNSPELLABLE` | `word` | no case: |\n"),
        ),
        "the row of the writer's reason UNSPELLABLE says no case, not why",
    ),
    (
        "a no case row of a reason of another format",
        editing(W_ROW, W_ROW + "| `UNSPELLABLE` | `blob` | no case: x |\n"),
        "UNSPELLABLE is no writer's reason of blob",
    ),
    (
        "no section of the bounds of a run of digits",
        editing("\n## The bounds of a run of digits\n", "\n## Digits\n"),
        "no section '## The bounds of a run of digits'",
    ),
    (
        "the bounds of a run of digits with no table",
        editing("| Option | Of | Reason |", "| Name | Of | Reason |"),
        "## The bounds of a run of digits has no table of options",
    ),
    (
        "a bound of a run of digits of no one option",
        editing(D_ROW, D_ROW + "\n| none | `word` | `DIGIT` |"),
        "a bound of a run of digits ['none'] names no one option",
    ),
    (
        "a bound of a run of digits of no format",
        editing(D_ROW, "| `max_digits` | none | `DIGIT` |"),
        "the bound of a run of digits max_digits is of no format",
    ),
    (
        "a bound of a run of digits of an unknown format",
        editing(D_ROW, D_ROW + "\n| `max_digits` | `nope` | `DIGIT` |"),
        "the bound max_digits is of nope, no format",
    ),
    (
        "a bound of a run of digits with another reason",
        editing(D_ROW, "| `max_digits` | `word` | `CHAR` |"),
        "max_digits of word bounds no run of digits with CHAR in check.py",
    ),
    (
        "a bound of a run of digits check.py does not name",
        editing(D_ROW, D_ROW + "\n| `max_length` | `word` | `DIGIT` |"),
        "max_length of word bounds no run of digits with DIGIT in check.py",
    ),
    (
        "a bound of a run of digits whose reason is no read's",
        both(
            replace_format("word", digit_bounds={"max_digits": "UNSPELLABLE"}),
            editing(D_ROW, "| `max_digits` | `word` | `UNSPELLABLE` |"),
        ),
        "UNSPELLABLE is no reason of a read of word",
    ),
    (
        "a bound of a run of digits with no row",
        editing(D_ROW, ""),
        "no row of '## The bounds of a run of digits' for max_digits of word",
    ),
    (
        "a bound of a run of digits where check.py names none",
        replace_format("word", digit_bounds={}),
        "max_digits of word bounds no run of digits with DIGIT in check.py",
    ),
    (
        "no section of the writer's reasons",
        editing("\n## The writer's reasons\n", "\n## The writers reasons\n"),
        'no section "## The writer\'s reasons"',
    ),
    (
        "the writer's reasons none and some",
        editing(
            "| Reason | Of |", "No format of this library has a writer's reason.\n\n| Reason | Of |"
        ),
        "says there is none, and lists some",
    ),
    (
        "the writer's reasons none, wrongly",
        editing(
            "| Reason | Of | What is wrong |\n|---|---|---|\n"
            + W_ROW
            + "| `SAME` | `word` | two letters the same, which a read refuses too |\n",
            "No format of this library has a writer's reason.\n",
        ),
        'no row of "## The writer\'s reasons" for SAME of word',
    ),
    (
        "the writer's reasons neither",
        editing("| Reason | Of |", "| Name | Of |"),
        "has no table of reasons, and not",
    ),
    (
        "a writer's reason's row of no one reason",
        editing(W_ROW, W_ROW + "| none | `word` | x |\n"),
        "a writer's reason's row ['none'] names no one reason",
    ),
    (
        "a writer's reason of no format",
        editing(W_ROW, W_ROW + "| `SAME` | none | x |\n"),
        "the writer's reason SAME is of no format",
    ),
    (
        "a writer's reason of an unknown format",
        editing(W_ROW, W_ROW + "| `SAME` | `nope` | x |\n"),
        "the writer's reason SAME is of nope, no format",
    ),
    (
        "a writer's reason of the wrong format",
        editing(W_ROW, W_ROW + "| `UNSPELLABLE` | `blob` | x |\n"),
        "UNSPELLABLE is no writer's reason of blob",
    ),
    (
        "a read's reason as a writer's",
        editing(W_ROW, W_ROW + "| `CHAR` | `word` | x |\n"),
        "CHAR is no writer's reason of word",
    ),
    (
        "a writer's reason's row dropped",
        editing(W_ROW, ""),
        'no row of "## The writer\'s reasons" for UNSPELLABLE of word',
    ),
    (
        "no section of the writer's options",
        editing("\n## The writer's options\n", "\n## The writers options\n"),
        'no section "## The writer\'s options"',
    ),
    (
        "the writer's options none and some",
        editing("| Option | Of |", "No option of this library is a writer's.\n\n| Option | Of |"),
        "says there is none, and lists some",
    ),
    (
        "the writer's options none, wrongly",
        editing(O_TABLE, "No option of this library is a writer's.\n"),
        'no row of "## The writer\'s options" for allow_upper of word',
    ),
    (
        "the writer's options neither",
        editing("| Option | Of |", "| Name | Of |"),
        "has no table of options, and not",
    ),
    (
        "a writer's option's row of no one option",
        editing(O_ROW, O_ROW + "| none | `word` |\n"),
        "a writer's option's row ['none'] names no one option",
    ),
    (
        "a writer's option of no format",
        editing(O_ROW, O_ROW + "| `allow_upper` | none |\n"),
        "the writer's option allow_upper is of no format",
    ),
    (
        "a writer's option of an unknown format",
        editing(O_ROW, O_ROW + "| `allow_upper` | `nope` |\n"),
        "the writer's option allow_upper is of nope, no format",
    ),
    (
        "a writer's option no option of its format",
        editing(O_ROW, O_ROW + "| `allow_upper` | `blob` |\n"),
        "allow_upper is no option of blob",
    ),
    (
        "a writer's option check.py does not name",
        editing(O_ROW, O_ROW + "| `max_length` | `word` |\n"),
        "max_length is no writer's option of word in check.py",
    ),
    (
        "a writer's option's row dropped",
        editing(O_ROW, ""),
        'no row of "## The writer\'s options" for allow_upper of word',
    ),
    (
        "no section of the limits",
        editing("\n## The limits\n", "\n## Limits\n"),
        "no section '## The limits'",
    ),
    (
        "the limits none and some",
        editing(
            "| Refusal | Reads |", "No refusal of this library is a limit.\n\n| Refusal | Reads |"
        ),
        "says no refusal is a limit, and lists some",
    ),
    (
        "the limits neither",
        editing("| Refusal | Reads |", "| Name | Reads |"),
        "has no table of refusals, and not",
    ),
    (
        "a limit's row of no one refusal",
        editing(
            "| `LONG` | `word` | a word | 4 |",
            "| `LONG` | `word` | a word | 4 |\n| none | `word` | x | 1 |",
        ),
        "a limit's row ['none'] names no one refusal",
    ),
    (
        "a limit of no format",
        editing("| `LONG` | `word` | a word | 4 |", "| `LONG` | none | a word | 4 |"),
        "the limit LONG reads no format",
    ),
    (
        "a limit of an unknown format",
        editing("| `LONG` | `word` | a word | 4 |", "| `LONG` | `nope` | a word | 4 |"),
        "the limit LONG reads nope, which is no format",
    ),
    (
        "a limit that is a writer's reason",
        editing("| `LONG` | `word` | a word | 4 |", "| `UNSPELLABLE` | `word` | a word | 4 |"),
        "the limit UNSPELLABLE is a writer's reason of word, and a writer's reason is no limit",
    ),
    (
        "a limit no reason of its format",
        editing("| `LONG` | `word` | a word | 4 |", "| `NOPE` | `word` | a word | 4 |"),
        "the limit NOPE is no reason of a read of word",
    ),
    (
        "a limit of no constraint of its format",
        editing("| `LONG` | `word` | a word | 4 |", "| `max_digits` | `word` | a word | 4 |"),
        "the limit max_digits is no constraint of word",
    ),
    (
        "a limit no text is refused for",
        editing("| `LONG` | `word` | a word | 4 |", "| `SAME` | `word` | a word | 4 |"),
        "no text of word is refused for the limit SAME",
    ),
    (
        "a ceiling row of no format",
        editing("| `word`, `blob` | 8 | 64 |", "| `word`, `blob` | 8 | 64 |\n| none | 8 | 64 |"),
        "a max_length row ['none'] names no format or a figure",
    ),
    (
        "a ceiling row of no figures",
        editing("| `word`, `blob` | 8 | 64 |", "| `word`, `blob` | eight | 64 |"),
        "the max_length row of ['word', 'blob'] has no figures",
    ),
    (
        "a ceiling row of a format of no max_length",
        editing("| `word`, `blob` | 8 | 64 |", "| `word`, `blob`, `yes` | 8 | 64 |"),
        "yes has no max_length constraint, and a row",
    ),
    (
        "two ceiling rows",
        editing(
            "| `addr`, with `wide` | 8 | 64 |",
            "| `addr`, with `wide` | 8 | 64 |\n| `word` | 8 | 64 |",
        ),
        "word has two max_length rows",
    ),
    (
        "a ceiling not eight times",
        editing("| `word`, `blob` | 8 | 64 |", "| `word`, `blob` | 8 | 63 |"),
        "is 63, not eight times its default 8",
    ),
    (
        "no ceiling row",
        editing("| `addr`, with `wide` | 8 | 64 |\n", ""),
        "no max_length row for addr",
    ),
    # The ceilings of max_length
    (
        "a max_length past its ceiling beside a text",
        adding(
            {
                "id": "w.past-ceiling",
                "format": "word",
                "options": {"max_length": 65},
                "input": "abc",
                "accepted": {"w": "abc"},
                "written": "abc",
            }
        ),
        "w: case w.past-ceiling: a max_length of 65, past its ceiling of 64, builds no parser",
    ),
    (
        "a max_length past its ceiling beside a value",
        setting("w.v-options", "options", {"max_length": 65}),
        "w: case w.v-options: a max_length of 65, past its ceiling of 64, builds no parser",
    ),
    (
        "a max_length past a qualified ceiling beside a text",
        setting("a.wide-long", "options", {"max_length": 65, "wide": True}),
        "a: case a.wide-long: a max_length of 65, past its ceiling of 64, builds no parser",
    ),
    (
        "a ceiling's row with an option that is not of its format",
        editing("| `addr`, with `wide` | 8 | 64 |", "| `addr`, with `narrow` | 8 | 64 |"),
        "README.md: the max_length row of addr is with narrow, no option of addr",
    ),
    (
        "a ceiling's row with an option of another format alone",
        editing("| `word`, `blob` | 8 | 64 |", "| `word`, `blob`, with `allow_upper` | 8 | 64 |"),
        "README.md: the max_length row of blob is with allow_upper, no option of blob",
    ),
    (
        "a ceiling's row with `with` and no option after it",
        editing("| `addr`, with `wide` | 8 | 64 |", "| `addr`, with | 8 | 64 |"),
        "README.md: the max_length row of ['addr'] is with no option",
    ),
    (
        "a disputed case past its ceiling",
        lambda h: h.disputed[0].__setitem__("options", {"max_length": 65}),
        "case w.disputed: a max_length of 65, past its ceiling of 64, builds no parser",
    ),
    (
        "the choices with a table of no row",
        editing("| A word of three letters | `w.ok` |\n", ""),
        "README.md: ## The choices has a table of no row, where none has no section",
    ),
    (
        "a ceiling's row whose default check.py does not name",
        replace_format("blob", defaults=frozenset()),
        "README.md: the max_length row gives blob a default, which check.py does not name",
    ),
    (
        "a table of ceilings of no row",
        editing("| `word`, `blob` | 8 | 64 |\n| `addr`, with `wide` | 8 | 64 |\n", ""),
        "README.md: the table of ceilings under '## The limits' has no row",
    ),
    # A section given twice, a row given twice and a table of no row
    *(
        (
            f"{heading} given twice",
            lambda hub, heading=heading: setattr(hub, "readme", hub.readme + f"\n{heading}\n"),
            f"README.md: {heading} is given 2 times",
        )
        for heading in (
            lc.CAPABILITIES,
            lc.CHOICES,
            lc.LIMITS,
            lc.WRITER_REASONS,
            lc.WRITER_OPTIONS,
            lc.DIGIT_BOUNDS,
        )
    ),
    (
        "a capability's row given twice",
        editing("| `octets` | 2 |\n", "| `octets` | 2 |\n| `octets` | 2 |\n"),
        "README.md: the capability octets has two rows",
    ),
    (
        "a capability's row given twice with another figure",
        editing("| `octets` | 2 |\n", "| `octets` | 3 |\n| `octets` | 2 |\n"),
        "README.md: the capability octets has two rows",
    ),
    (
        "a family's row given twice",
        editing("| [`a`](a.json) | 2 |\n", "| [`a`](a.json) | 2 |\n| [`a`](a.json) | 2 |\n"),
        "README.md: a has two rows in the table of families",
    ),
    (
        "a limit's row given twice",
        editing("| `LONG` | `word` | a word | 4 |", "| `LONG` | `word` | a word | 4 |\n" * 2),
        "README.md: the limit LONG of word is given twice",
    ),
    (
        "a limit's row that names its format twice",
        editing("| `LONG` | `word` | a word | 4 |", "| `LONG` | `word`, `word` | a word | 4 |"),
        "README.md: the limit LONG of word is given twice",
    ),
    (
        "the limits with a table of no row",
        editing("| `LONG` | `word` | a word | 4 |\n", ""),
        "README.md: ## The limits has a table of no row, where none says",
    ),
    (
        "the writer's reasons with a table of no row",
        editing(
            W_ROW + "| `SAME` | `word` | two letters the same, which a read refuses too |\n", ""
        ),
        "README.md: ## The writer's reasons has a table of no row, where none says",
    ),
    (
        "the writer's options with a table of no row",
        editing(O_ROW, ""),
        "README.md: ## The writer's options has a table of no row, where none says",
    ),
    (
        "the bounds of a run of digits with a table of no row",
        editing(D_ROW, ""),
        "README.md: ## The bounds of a run of digits has a table of no row, where none has no",
    ),
    # The contract between the markers
    (
        "the contract edited in the hub",
        editing("\n## Discovery\n", "\n## Discovery of the suite\n"),
        "README.md: the contract between the markers is not the contract of version 3 as it stands",
    ),
    (
        "the contract with a line added at its end",
        editing("\n" + lc.END, "\n.\n" + lc.END),
        "README.md: the contract between the markers is not the contract of version 3 as it stands",
    ),
    (
        "no end marker",
        editing(lc.END, ""),
        "README.md: no one line '<!-- common: begin -->' before one line '<!-- common: end -->'",
    ),
    (
        "the markers given twice",
        lambda hub: setattr(hub, "readme", hub.readme + CONTRACT + "\n"),
        "README.md: no one line '<!-- common: begin -->' before one line '<!-- common: end -->'",
    ),
    (
        "the markers in the wrong order",
        lambda hub: setattr(
            hub,
            "readme",
            hub.readme.replace(lc.BEGIN, "@@").replace(lc.END, lc.BEGIN).replace("@@", lc.END),
        ),
        "README.md: no one line '<!-- common: begin -->' before one line '<!-- common: end -->'",
    ),
    (
        "a lone first marker after the last",
        lambda hub: setattr(hub, "readme", hub.readme + lc.BEGIN + "\n"),
        "README.md: no one line '<!-- common: begin -->' before one line '<!-- common: end -->'",
    ),
    (
        "a marker within a line",
        editing(lc.BEGIN + "\n", lc.BEGIN + " \n"),
        "README.md: no one line '<!-- common: begin -->' before one line '<!-- common: end -->'",
    ),
    # The suite
    ("no file", lambda h: h.cases.clear(), "no *.json in"),
    ("no case", lambda h: [c.clear() for c in h.cases.values()], "no case in any file of"),
]


# What each fault the write plant notes is reported as: a part of the note, and of the fault.
PLANTED = [
    ("a count put beside", "the value written out broke it"),
    ("the count dropped", "that holds no count"),
    ("the count set to", "does not break the"),
    ("the count moved by one", "is not the text's"),
    ("a count beside", "which bounds no length"),
    ("options of a length", "write_options marks"),
    ("max_length set below", "an accepted text of"),
    ("the row of the writer's reason", 'no row of "## The writer\'s reasons"'),
    ("no write breaks dropped", "which its write of a value judges"),
]


class TestChecker(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="ltr8cases-test-"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp)

    def test_right(self) -> None:
        faults, exceptions = check(Hub(), self.tmp / "right")
        assert faults == [], faults
        assert exceptions == ["w.exception"], exceptions

    def test_right_marks(self) -> None:
        hub = Hub()
        counts: dict[str, int] = {}
        for cases in hub.cases.values():
            for case in cases:
                for mark in lc.marks(case, SPEC):
                    counts[mark] = counts.get(mark, 0) + 1
        assert "CHAR" not in counts, "a read's reason of a value marks no capability"
        assert "DIGIT" not in counts
        assert counts["write_options"] == 8, counts

    def test_wrong(self) -> None:
        names = [name for name, _, _ in WRONG]
        assert len(names) == len(set(names)), "two variants of one name"
        for name, change, expected in WRONG:
            with self.subTest(name):
                hub = Hub()
                change(hub)
                faults, _ = check(hub, self.tmp / "wrong")
                assert any(expected in f for f in faults), (expected, faults[:6])

    def test_both_faults_of_a_refusal(self) -> None:
        hub = Hub()
        refusing("w.set", {"constraint": "nope", "count": "x"})(hub)
        faults, _ = check(hub, self.tmp / "both")
        assert any("has no constraint 'nope'" in f for f in faults), faults
        assert any("the count 'x' is no integer" in f for f in faults), faults

    def test_right_variants(self) -> None:
        """Changes the checker must pass: what it cannot know, and what the contract allows."""
        right: list[tuple[str, Callable[[Hub], None]]] = [
            # The count of a refused write is of a text no case states.
            (
                "a value's count past its written",
                refusing("w.v-long", {"constraint": "max_length", "count": 99}),
            ),
            # A value length counts octets, which the checker does not count.
            (
                "a value length's count not the text's",
                refusing("b.long", {"constraint": "max_length", "count": 4}),
            ),
            # A written that breaks a value length is no spelling out of bounds.
            ("a value length's written past it", setting("b.ok", "written", "AQIDBA")),
            # A qualified default holds of no case without its option.
            (
                "a long text without the option of a qualified default",
                both(
                    setting("a.plain-long", "input", "x" * 20),
                    setting("a.plain-long", "accepted", "x" * 20),
                ),
            ),
            # A spelling out of bounds under a default is the exception, and no fault.
            ("a spelling out of bounds under a default", setting("w.ok", "written", "abcdefghi")),
            # A written past the ceiling: the write is refused, and no parser writes it.
            ("a written past the ceiling", setting("w.exception", "written", "a" * 65)),
            # A max_length at its ceiling builds a parser.
            ("a max_length at its ceiling", setting("w.v-options", "options", {"max_length": 64})),
            # Options past the ceiling build no parser, which a case of no subject states.
            (
                "a max_length past its ceiling refused its options",
                both(
                    adding(
                        {
                            "id": "w.past-ceiling",
                            "format": "word",
                            "options": {"max_length": 65},
                            "refused": {"options": True},
                        }
                    ),
                    editing("| [`w`](w.json) | 28 |", "| [`w`](w.json) | 29 |"),
                    editing("| Total | 40 |", "| Total | 41 |"),
                ),
            ),
            # A ceiling qualified by an option holds of no case that does not set it.
            (
                "a max_length past a qualified ceiling, without its option",
                both(
                    setting("a.wide-long", "options", {"max_length": 65}),
                    setting("a.wide-long", "input", "x" * 66),
                    refusing("a.wide-long", {"constraint": "max_length", "count": 66}),
                ),
            ),
            # A marker quoted within a line, before the contract or after it, is no marker.
            (
                "a marker quoted before the contract and after it",
                both(
                    editing(lc.BEGIN + "\n", f"It runs from `{lc.BEGIN}`.\n\n{lc.BEGIN}\n"),
                    editing(lc.END + "\n", f"{lc.END}\n\nIt ends at `{lc.END}`.\n"),
                ),
            ),
            # One limit of two formats, a row of each.
            (
                "a limit of two formats in two rows",
                both(
                    replace_format("blob", reasons={"CHAR": True, "LONG": False}),
                    editing(
                        "| `LONG` | `word` | a word | 4 |",
                        "| `LONG` | `word` | a word | 4 |\n| `LONG` | `blob` | a blob | 4 |",
                    ),
                    adding(
                        {
                            "id": "b.limit",
                            "format": "blob",
                            "input": "zzzz",
                            "refused": {"reason": "LONG"},
                        }
                    ),
                    editing("| [`b`](b.json) | 6 |", "| [`b`](b.json) | 7 |"),
                    editing("| Total | 40 |", "| Total | 41 |"),
                ),
            ),
        ]
        for name, change in right:
            with self.subTest(name):
                hub = Hub()
                change(hub)
                faults, _ = check(hub, self.tmp / "right-variant")
                assert faults == [], faults

    def test_default_exception(self) -> None:
        hub = Hub()
        setting("w.ok", "written", "abcdefghi")(hub)
        _, exceptions = check(hub, self.tmp / "default")
        assert exceptions == ["w.ok", "w.exception"], exceptions

    def test_answer_capabilities_at_zero(self) -> None:
        """A suite with no refused value and no count lists both capabilities of an answer at 0."""
        hub = Hub()
        for family, cases in hub.cases.items():
            keep = []
            for case in cases:
                refused = case.get("refused", {})
                if ("value" in case and "refused" in case) or "count" in refused:
                    continue
                keep.append(case)
            hub.cases[family] = keep
        hub.spec = lc.Spec(
            {
                n: dataclasses.replace(
                    f, write_reasons=frozenset(), plain_write_options=frozenset()
                )
                for n, f in SPEC.formats.items()
            },
            SPEC.marks,
        )
        counts = {f: len(c) for f, c in hub.cases.items()}
        capabilities: dict[str, int] = {}
        for cases in hub.cases.values():
            for case in cases:
                for mark in lc.marks(case, hub.spec):
                    capabilities[mark] = capabilities.get(mark, 0) + 1
        assert "write_reasons" not in capabilities
        assert "count" not in capabilities
        rows = "".join(f"| `{k}` | {v} |\n" for k, v in capabilities.items())
        rows += "| `write_reasons` | 0 |\n| `count` | 0 |\n"
        families = "".join(f"| [`{f}`]({f}.json) | {n} |\n" for f, n in sorted(counts.items()))
        hub.readme = (
            README.split("## The families", maxsplit=1)[0]
            + "## The families\n\n| Family | Cases |\n|---|---:|\n"
            + families
            + f"| Total | {sum(counts.values())} |\n\n## The capabilities\n\n"
            + "| Capability | Cases |\n|---|---:|\n"
            + rows
            + "\n## The writer's reasons\n\nNo format of this library has a writer's reason.\n"
            + "\n## The writer's options\n\nNo option of this library is a writer's.\n\n"
            + "## The limits\n\n"
            + README.split("## The limits\n\n")[1]
        )
        # A suite with no refused value has none for each constraint, which a format that writes a
        # value is held to: those faults are not this test's.
        faults = [f for f in check(hub, self.tmp / "zero")[0] if UNJUDGED not in f]
        assert faults == [], faults
        hub.edit("| `count` | 0 |\n", "")
        faults = [f for f in check(hub, self.tmp / "zero")[0] if UNJUDGED not in f]
        assert faults == ["README.md: no row for the capability count"], faults

    def test_written(self) -> None:
        hub = Hub()
        cases_dir = hub.write(self.tmp / "written")
        families = [lc.Family(f, ABOUT[f], c) for f, c in hub.cases.items()]
        faults: list[str] = []
        lc.check_written(cases_dir, families, faults)
        assert faults == [], faults
        families[0].cases = families[0].cases[1:]
        lc.check_written(cases_dir, families, faults)
        assert faults == ["w.json: not as write_cases.py writes it"], faults

    def test_text_count(self) -> None:
        assert lc.text_count({"input": E * 3}) == 3
        assert lc.text_count({"input": [97, 0xD800, 98]}) == 3
        assert lc.text_count({"octets": "e282"}) == 1
        assert lc.text_count({"octets": "eda080"}) == 3
        assert lc.text_count({"octets": "f09f9880ff"}) == 2
        assert lc.text_count({"value": "x"}) is None

    def test_written_refusal(self) -> None:
        fmt = SPEC.formats["word"]
        defaults = {"word": (8, frozenset()), "blob": (8, frozenset())}
        case = {
            "format": "word",
            "options": {"max_length": 3},
            "input": "abc",
            "accepted": {"w": "abc"},
            "written": "abcd",
        }
        assert lc.written_refusal(case, fmt, defaults) == {"constraint": "max_length", "count": 4}
        case["written"] = "abc"
        assert lc.written_refusal(case, fmt, defaults) is None
        blob = {
            "format": "blob",
            "options": {"max_length": 1},
            "input": "AQID",
            "accepted": "00",
            "written": "AQIDBAUG",
        }
        assert lc.written_refusal(blob, SPEC.formats["blob"], defaults) is None

    def test_write(self) -> None:
        """A hub's own means of a write: the right suite agrees with it, and a hub that gives none
        is judged as before."""
        hub = Hub()
        WRITING(hub)
        faults, _ = check(hub, self.tmp / "write")
        assert faults == [], faults
        hub = Hub()
        setting("w.v-ok", "written", "abd")(hub)
        faults, _ = check(hub, self.tmp / "no-write")
        assert not any("hub's write" in f for f in faults), faults

    def test_write_judges_no_faulted_case(self) -> None:
        """The hub's write judges no disputed case, and no case the contract has found a fault in:
        each such case gets the contract's fault alone."""
        hub = Hub()
        WRITING(hub)
        hub.disputed.append(
            {
                "id": "w.disputed-value",
                "format": "word",
                "value": {"w": "ab"},
                "refused": {"reason": "CHAR"},
                "dispute": "One side writes it, the other refuses it.",
            }
        )
        faults, _ = check(hub, self.tmp / "disputed")
        assert faults == [], faults
        for change, fault in (
            (refusing("w.v-read", []), "w: case w.v-read: refused is no object"),
            (refusing("w.v-read", {"options": True}), "w: case w.v-read: options refused"),
            (setting("w.v-read", "value", {"x": 1}), "w: case w.v-read: the value is"),
            (setting("w.v-read", "options", {"nope": 1}), "w: case w.v-read: word has no option"),
        ):
            hub = Hub()
            WRITING(hub)
            change(hub)
            faults, _ = check(hub, self.tmp / "faulted")
            mine = [f for f in faults if f.startswith("w: case w.v-read:")]
            assert mine, (fault, faults)
            assert mine[0].startswith(fault), (fault, faults)
            assert not any("hub's write" in f for f in mine), mine

    def test_former_field(self) -> None:
        """A check.py that passes a field of an older version is told what it became."""
        said = former(writer_options=True)
        assert "Format takes no ['writer_options'] at version 3" in said, said
        assert "writer_options is plain_write_options" in said, said
        assert "A hub that moves to version 3 changes its check.py" in said, said
        said = former(nope=1)
        assert "nope is no field" in said, said
        assert "A hub that moves" not in said, said

    def test_no_file_holds_no_value_constraint(self) -> None:
        """A suite of no file is faulted for that, and not for each constraint with no value."""
        hub = Hub()
        hub.cases.clear()
        faults, _ = check(hub, self.tmp / "none")
        assert any("no *.json in" in f for f in faults), faults
        assert not any(UNJUDGED in f for f in faults), faults

    def test_unbroken(self) -> None:
        """A constraint the README says no write of a value can break holds no value case, and
        the duty is not asked of it."""
        hub = Hub()
        unbreakable(hub)
        faults, _ = check(hub, self.tmp / "unbroken")
        assert faults == [], faults

    def test_writes_with_no_written(self) -> None:
        """A format may write values, through value cases, while its reads hold no written."""
        hub = Hub()
        writing_addr(hub)
        faults, _ = check(hub, self.tmp / "addr-writes")
        assert faults == [], faults

    def test_rounding(self) -> None:
        """A case read under a step of an exact value, whose value's write is refused for it, has
        its partner; a format with no write of the hub's own is not held to one."""
        hub = Hub()
        rounding(hub)
        faults, _ = check(hub, self.tmp / "rounding")
        assert faults == [], faults
        hub = Hub()
        rounding(hub, write=None)
        hub.cases["n"].remove(hub.case("n.partner"))
        hub.edit("| [`n`](n.json) | 6 |", "| [`n`](n.json) | 5 |")
        hub.edit("| Total | 46 |", "| Total | 45 |")
        faults, _ = check(hub, self.tmp / "rounding-unwritten")
        assert faults == [], faults
        faulted = (
            ("options", {"step": 2}),
            ("options", {"nope": "1"}),
            ("options", {"step": "1.5", "wide": "x"}),
            ("accepted", -1),
        )
        for name, value in faulted:
            hub = Hub()
            rounding(hub, write=raising)
            num = hub.spec.formats["num"]
            wide = dataclasses.replace(num, options={**num.options, "wide": lc.a_bool})
            hub.spec = lc.Spec({**hub.spec.formats, "num": wide}, hub.spec.marks)
            setting("n.round", name, value)(hub)
            faults, _ = check(hub, self.tmp / "rounding-faulted")
            assert faults, (name, value)
            judged = "case n.round: the hub's write cannot judge the value read"
            assert not any(judged in f for f in faults), faults
        hub = Hub()
        rounding(hub)
        setting("n.round", "options", {"step": "0.5"})(hub)
        faults, _ = check(hub, self.tmp / "rounding-whole")
        assert faults == [], faults

    def test_rounding_asks_only_its_bound(self) -> None:
        """No partner is asked of a case that does not set the bound, nor of a write refused for
        another constraint than the bound."""

        def other(value: int, options: dict) -> tuple:
            if value == 4 and "wide" in options:
                return ("constraint", "step", None)
            if value == 4:
                return ("constraint", "min", None)
            return num_write(value, options)

        hub = Hub()
        rounding(hub, write=other)
        formats = dict(hub.spec.formats)
        num = formats["num"]
        formats["num"] = dataclasses.replace(
            num, options={**num.options, "wide": lc.a_bool}, constraints=num.constraints | {"min"}
        )
        hub.spec = lc.Spec(formats, hub.spec.marks)
        hub.cases["n"].remove(hub.case("n.partner"))
        hub.cases["n"].remove(hub.case("n.v-step"))
        hub.cases["n"].append(
            {"id": "n.wide", "format": "num", "options": {"wide": True}, "input": "4.5",
             "accepted": 4, "written": "4"}
        )  # fmt: skip
        faults, _ = check(hub, self.tmp / "rounding-bound")
        assert not any("no case reads its written" in f for f in faults), faults

    def test_two_units(self) -> None:
        """A length of two units: a refusal whose text is within it holds no count, and one whose
        text breaks it holds the text's; the right suite so made passes."""
        hub = Hub()
        counting_twice(hub)
        faults, _ = check(hub, self.tmp / "two")
        assert faults == [], faults

    def test_write_after_another_fault(self) -> None:
        """The hub's write judges each case on its own: a fault in an earlier case leaves a later
        case still held to the write."""
        hub = Hub()
        WRITING(hub)
        refusing("a.wide-long", [])(hub)
        setting("w.v-ok", "written", "abd")(hub)
        faults, _ = check(hub, self.tmp / "after")
        assert any("case a.wide-long: refused is no object" in f for f in faults), faults
        assert any("case w.v-ok: written 'abd', where the hub's write" in f for f in faults), faults

    def test_no_case(self) -> None:
        """A writer's reason no file can hold a value for: its row says no case, and no case
        states it, and no capability counts it."""
        hub = Hub()
        hub.cases["w"].remove(hub.case("w.v-unspellable"))
        hub.edit(W_ROW, "| `UNSPELLABLE` | `word` | no case: a value no file can hold |\n")
        hub.edit("| `UNSPELLABLE` | 1 |\n", "")
        hub.edit("| `write_reasons` | 10 |", "| `write_reasons` | 9 |")
        hub.edit("| [`w`](w.json) | 28 |", "| [`w`](w.json) | 27 |")
        hub.edit("| Total | 40 |", "| Total | 39 |")
        faults, _ = check(hub, self.tmp / "no-case")
        assert faults == [], faults
        hub.edit("| `count` | 15 |", "| `count` | 15 |\n| `UNSPELLABLE` | 0 |")
        faults, _ = check(hub, self.tmp / "no-case")
        assert faults == ["README.md: a row for the capability UNSPELLABLE, which no case marks"]

    def test_rewrite(self) -> None:
        """The write again of a value refused for a constraint: the case's own refusal, or a length
        the case sets, and never a length it holds by default."""
        word, blob = SPEC.formats["word"], SPEC.formats["blob"]
        plain = {"format": "word", "options": {"set": ["x"]}, "input": "abc",
                 "refused": {"constraint": "set"}}  # fmt: skip
        assert lc.takes_rewrite(plain, word, {"constraint": "set"})
        assert not lc.takes_rewrite(plain, word, {"constraint": "max_length"}), "a default"
        assert not lc.takes_rewrite(plain, word, {"constraint": "max_length", "count": 9})
        assert not lc.takes_rewrite(plain, word, {"reason": "CHAR"})
        bounded = {"format": "word", "options": {"min_length": 5, "set": ["x"]}, "input": "abcde",
                   "refused": {"constraint": "set"}}  # fmt: skip
        assert lc.takes_rewrite(bounded, word, {"constraint": "min_length"})
        assert lc.takes_rewrite(bounded, word, {"constraint": "min_length", "count": 3})
        assert not lc.takes_rewrite(bounded, word, {"constraint": "max_length"})
        assert not lc.takes_rewrite(bounded, word, {"constraint": "length"})
        assert lc.rewrite_refusals(bounded, word) == [
            {"constraint": "set"},
            {"constraint": "min_length"},
        ]
        octets = {"format": "blob", "options": {"max_length": 2}, "input": "AQID",
                  "refused": {"constraint": "max_length", "count": 3}}  # fmt: skip
        assert lc.takes_rewrite(octets, blob, {"constraint": "max_length", "count": 3})
        assert not lc.takes_rewrite(octets, blob, {"constraint": "max_length", "count": 4})
        assert not lc.takes_rewrite(octets, blob, {"constraint": "max_length"})
        assert lc.rewrite_refusals({"format": "word", "input": "a!", "refused": {"reason": "CHAR",
                                    "index": 1}}, word) == []  # fmt: skip

    def test_rewrite_of_two_units(self) -> None:
        """A read refused for a length of two units that its text is within is read again, and
        its write's refusal is taken with a count that breaks the case's bound, by its options or
        by the default."""
        word = dataclasses.replace(SPEC.formats["word"], two_unit_lengths=frozenset({"max_length"}))
        defaults = lc.length_defaults(README.splitlines())
        set_bound = DIGITS_OUT
        assert lc.takes_rewrite(set_bound, word, {"constraint": "max_length", "count": 4})
        assert lc.takes_rewrite(set_bound, word, {"constraint": "max_length", "count": 4}, defaults)
        assert not lc.takes_rewrite(set_bound, word, {"constraint": "max_length", "count": 3})
        assert not lc.takes_rewrite(set_bound, word, {"constraint": "max_length"})
        assert not lc.takes_rewrite(set_bound, word, {"constraint": "max_length", "count": "4"})
        assert not lc.takes_rewrite(set_bound, word, {"constraint": "set", "count": 4})
        odd = {"constraint": "max_length", "count": 4, "index": 0}
        assert not lc.takes_rewrite(set_bound, word, odd)
        by_default = DIGITS_DEFAULT
        assert lc.takes_rewrite(
            by_default, word, {"constraint": "max_length", "count": 9}, defaults
        )
        assert not lc.takes_rewrite(
            by_default, word, {"constraint": "max_length", "count": 8}, defaults
        )
        for count, taken in ((-1, False), (0, True), (5, True), (True, False)):
            refusal = {"constraint": "max_length", "count": count}
            assert lc.takes_rewrite(by_default, word, refusal) is taken, ("no bound", count)
            assert not lc.takes_rewrite(by_default, word, refusal, defaults), ("by default", count)
        assert lc.takes_rewrite(by_default, word, {"constraint": "max_length", "count": 8})
        plain = SPEC.formats["word"]
        assert not lc.takes_rewrite(set_bound, plain, {"constraint": "max_length", "count": 4})

    def test_length_defaults(self) -> None:
        lines = README.splitlines()
        defaults = lc.length_defaults(lines)
        assert defaults["word"] == (8, frozenset()), defaults
        assert defaults["addr"] == (8, frozenset({"wide"})), defaults
        assert lc.length_bound({"format": "addr"}, "max_length", defaults) is None
        assert (
            lc.length_bound({"format": "addr", "options": {"wide": True}}, "max_length", defaults)
            == 8
        )
        assert lc.length_bound({"format": "word"}, "min_length", defaults) is None

    def test_length_ceilings(self) -> None:
        ceilings = lc.length_ceilings(README.splitlines())
        assert ceilings == {
            "word": (64, frozenset()),
            "blob": (64, frozenset()),
            "addr": (64, frozenset({"wide"})),
        }, ceilings
        assert lc.length_ceiling({"format": "addr"}, ceilings) is None
        assert lc.length_ceiling({"format": "addr", "options": {"wide": True}}, ceilings) == 64
        assert lc.length_ceiling({"format": "addr", "options": {"wide": False}}, ceilings) is None
        # A row of two cells is no row of the table.
        row = "| `addr`, with `wide` | 8 | 64 |"
        lines = README.replace(row, row + "\n| `yes` | 8 |").splitlines()
        assert "yes" not in lc.length_ceilings(lines), lc.length_ceilings(lines)
        assert "yes" not in lc.length_defaults(lines), lc.length_defaults(lines)
        assert lc.length_ceiling({"format": "yes"}, ceilings) is None

    def test_spelt_options(self) -> None:
        """The parser that writes an accepted case's written: a max_length it breaks, set or by
        its default, at the ceiling; another bound it breaks that the case sets left out; and none
        where it is past the ceiling, or breaks another bound held by its default."""
        lines = README.splitlines()
        defaults, ceilings = lc.length_defaults(lines), lc.length_ceilings(lines)
        word, blob = SPEC.formats["word"], SPEC.formats["blob"]

        def spelt(written: str, fmt: lc.Format = word, **options) -> dict | None:
            case = {"format": fmt.name, "input": "abc", "accepted": {"w": "abc"}}
            case = {**case, "written": written, **({"options": options} if options else {})}
            return lc.spelt_options(case, fmt, defaults, ceilings)

        assert spelt("abc") == {}, "no spelling out of bounds: the case's own options"
        assert spelt("abc", allow_upper=True) == {"allow_upper": True}
        assert spelt("abcd", max_length=3) == {"max_length": 64}, "set"
        assert spelt("abcd", max_length=3, set=["x"]) == {"max_length": 64, "set": ["x"]}
        assert spelt("a" * 9) == {"max_length": 64}, "by its default"
        assert spelt("a" * 64, max_length=3) == {"max_length": 64}, "at the ceiling"
        assert spelt("a" * 65, max_length=3) is None, "past the ceiling, set"
        assert spelt("a" * 65) is None, "past the ceiling, by its default"
        assert spelt("ab", min_length=3) == {}, "another bound set, left out"
        assert spelt("abcd", length=3) == {}
        assert spelt("a" * 9, length=3) == {"max_length": 64}, "two bounds, each lifted"
        assert spelt("ab", min_length=3, max_length=5) == {"max_length": 5}
        # A bound on the value judges no spelling.
        assert spelt("AQIDBAUGBwgJ", blob, max_length=1) == {"max_length": 1}
        addr = {"format": "addr", "options": {"max_length": 3}, "input": "xxx", "accepted": "xxx"}
        assert lc.spelt_options({**addr, "written": "xxxx"}, SPEC.formats["addr"], {}, {}) is None
        assert lc.spelt_options({**addr, "written": "xxx"}, SPEC.formats["addr"], {}, {}) == {
            "max_length": 3
        }
        assert lc.spelt_options({"format": "word", "input": "a"}, word, defaults, ceilings) is None

    def test_contract_digest(self) -> None:
        """The digest the tool carries is of the contract of docs/case-format.md, as sync.py writes
        it into each hub's README."""
        digest = hashlib.sha256(CONTRACT.encode("utf-8")).hexdigest()
        assert digest == lc.CONTRACT_DIGEST, "the contract changed: set CONTRACT_DIGEST to this"
        assert CONTRACT.startswith(lc.BEGIN), CONTRACT[:40]
        assert CONTRACT.endswith(lc.END), CONTRACT[-40:]


class TestPlant(unittest.TestCase):
    """Each kind of plant, run on the hub, and the checker on the copy."""

    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="ltr8cases-plant-"))
        self.cases = Hub().write(self.tmp / "hub")

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp)

    def faults_of(self, out: Path, spec: lc.Spec = SPEC) -> list[str]:
        faults: list[str] = []
        lc.check_suite(out, spec, faults)
        return faults

    def test_answer(self) -> None:
        out = self.tmp / "answer"
        notes = lc.plant("answer", self.cases, out)
        assert len(notes) == 7, notes
        before = {c["id"]: c for cs in CASES.values() for c in cs}
        after = {
            c["id"]: c
            for p in lc.family_files(out)
            for c in json.loads(p.read_text("ascii"))["cases"]
        }
        changed = sorted(i for i in before if before[i] != after.get(i))
        assert changed == sorted(notes), (changed, notes)

    def test_layout(self) -> None:
        out = self.tmp / "layout"
        notes = lc.plant("layout", self.cases, out)
        assert len(notes) == 4, notes
        faults = self.faults_of(out)
        for fault in ("not laid out", "is also in", "a byte that is not printable ASCII"):
            assert any(fault in f for f in faults), (fault, faults)

    def reported(self, notes: list[str], faults: list[str]) -> None:
        """Each fault the write plant notes is reported, of the case it names where it names one."""
        for note in notes:
            where, what = note.split(": ", 1)
            expected = next(fault for part, fault in PLANTED if part in what)
            if expected == "which its write of a value judges":
                found = [f for f in faults if expected in f]
            elif where == "README.md" or expected == "write_options marks":
                found = [f for f in faults if f.startswith("README.md") and expected in f]
            else:
                found = [f for f in faults if f"case {where}:" in f and expected in f]
            assert found, (note, expected, faults)

    def test_write(self) -> None:
        out = self.tmp / "write"
        notes = lc.plant("write", self.cases, out, SPEC)
        assert len(notes) == 7, notes
        self.reported(notes, self.faults_of(out))

    def test_write_where_lengths_count_the_value(self) -> None:
        """On a hub whose every length counts the value, the plant plants no text's count and no
        accepted text's bound, which its checker cannot see, and the checker reports the rest."""
        formats = {
            n: dataclasses.replace(f, value_lengths=f.constraints & set(lc.LENGTHS))
            for n, f in SPEC.formats.items()
        }
        blind = lc.Spec(formats, SPEC.marks)
        out = self.tmp / "write-blind"
        notes = lc.plant("write", self.cases, out, blind)
        assert len(notes) == 5, notes
        assert not any("moved by one" in n or "set below" in n for n in notes), notes
        self.reported(notes, self.faults_of(out, blind))

    def test_write_where_a_length_counts_two_units(self) -> None:
        """A bound of two units takes a count where none may be, and loses one where one must be,
        and the checker reports each."""
        hub = Hub()
        counting_twice(hub)
        cases = hub.write(self.tmp / "two")
        out = self.tmp / "write-two"
        notes = lc.plant("write", cases, out, hub.spec)
        put = "w.digits-out: a count put beside a length of two units the text is within"
        assert put in notes, notes
        assert any("the count dropped where a length of two units needs one" in n for n in notes)
        self.reported(notes, self.faults_of(out, hub.spec))

    def test_write_of_a_constraint_no_write_breaks(self) -> None:
        """The row of a constraint no write breaks is dropped, and the duty is then reported."""
        hub = Hub()
        unbreakable(hub)
        cases = hub.write(self.tmp / "unbroken")
        out = self.tmp / "write-unbroken"
        notes = lc.plant("write", cases, out, hub.spec)
        row = "README.md: the row of the constraint refuse_breaks no write breaks dropped"
        assert row in notes, notes
        self.reported(notes, self.faults_of(out, hub.spec))

    def test_write_of_a_refusal_with_no_count(self) -> None:
        """A suite whose refusal for a length holds no count, as a suite at version 2 or a faulty
        one may, takes the write's plants without raising, and drops no count from it."""
        hub = Hub()
        refusing("a.wide-long", {"constraint": "max_length"})(hub)
        cases = hub.write(self.tmp / "uncounted")
        notes = lc.plant("write", cases, self.tmp / "write-uncounted", SPEC)
        assert notes, notes
        assert not any(n.startswith("a.wide-long: the count dropped") for n in notes), notes

    def test_write_where_nothing_fits(self) -> None:
        """A suite that holds nothing a fault of a write needs says so, and plants nothing."""
        cases = self.tmp / "bare"
        cases.mkdir()
        about = "Whether a text is a yes."
        yes = [c for c in CASES["y"] if "refused" not in c]
        (cases / "y.json").write_text(lc.dump_family("y", about, yes), "ascii")
        (cases / "README.md").write_text("# The cases\n", "utf-8")
        out = self.tmp / "write-bare"
        notes = lc.plant("write", cases, out, SPEC)
        assert notes == [
            "the suite: no case and no row holds what a fault of a write needs, so none planted"
        ], notes
        assert (out / "y.json").read_text("ascii") == (cases / "y.json").read_text("ascii")

    def test_write_drops_no_count_that_is_not_there(self) -> None:
        """Where the first refusal for a length is one of two units that holds no count, the plant
        drops a count from another."""
        hub = Hub()
        counting_twice(hub)
        for family in ("a", "b"):
            hub.cases[family] = [
                c
                for c in hub.cases[family]
                if c.get("refused", {}).get("constraint") not in lc.LENGTHS
            ]
        hub.cases["w"].insert(0, hub.cases["w"].pop())
        cases = hub.write(self.tmp / "two-first")
        out = self.tmp / "write-two-first"
        notes = lc.plant("write", cases, out, hub.spec)
        dropped = [n for n in notes if n.startswith("w.") and "the count dropped from" in n]
        assert dropped, notes
        assert not dropped[0].startswith("w.digits-"), notes
        self.reported(notes, self.faults_of(out, hub.spec))

    def test_write_beside_a_plain_max_length(self) -> None:
        """A format whose writer's options hold max_length takes no plant of options of a length
        beside a value, which would mark no write_options: the plant goes to another, or to none."""
        formats = dict(SPEC.formats)
        formats["word"] = dataclasses.replace(
            formats["word"], plain_write_options=frozenset({"allow_upper", "max_length"})
        )
        spec = lc.Spec(formats, SPEC.marks)
        notes = lc.plant("write", self.cases, self.tmp / "write-plain", spec)
        planted = [n for n in notes if "options of a length" in n]
        assert planted == ["b.v: options of a length beside a value that held none"], notes
        self.reported(notes, self.faults_of(self.tmp / "write-plain", spec))
        hub = Hub()
        hub.cases["b"] = [c for c in hub.cases["b"] if "value" not in c]
        cases = hub.write(self.tmp / "no-blob-value")
        notes = lc.plant("write", cases, self.tmp / "no-blob-value-plain", spec)
        assert not [n for n in notes if "options of a length" in n], notes
        notes = lc.plant("write", cases, self.tmp / "no-blob-value-word", SPEC)
        planted = [n for n in notes if "options of a length" in n]
        assert len(planted) == 1, notes
        assert planted[0].startswith("w."), planted

    def test_layout_with_no_file_of_two_cases(self) -> None:
        hub = Hub()
        for family in hub.cases:
            hub.cases[family] = hub.cases[family][:1]
        cases = hub.write(self.tmp / "single")
        out = self.tmp / "single-layout"
        notes = lc.plant("layout", cases, out)
        assert notes[2] == "no file holds two cases: no id repeated, and none of that kind planted"
        faults = self.faults_of(out)
        assert not any("is also in" in f for f in faults), faults

    def test_write_needs_spec(self) -> None:
        with self.assertRaises(ValueError):  # noqa: PT027
            lc.plant("write", self.cases, self.tmp / "none")

    def test_write_from_the_command_line(self) -> None:
        """The command reads the hub's check.py beside the tool, and the hub's check.py --cases
        reports what it planted."""
        tools = self.tmp / "hub" / "conformance" / "tools"
        tools.mkdir()
        shutil.copy2(HERE / "ltr8cases.py", tools / "ltr8cases.py")
        (tools / "check.py").write_text(CHECK, encoding="utf-8")
        env = {"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"}
        out = self.tmp / "planted"
        run = subprocess.run(
            [
                sys.executable,
                "-I",
                str(tools / "ltr8cases.py"),
                "plant",
                "--kind",
                "write",
                "--out",
                str(out),
            ],
            capture_output=True,
            text=True,
            env=env,
            check=False,
        )
        assert run.returncode == 0, run.stderr
        assert len(run.stdout.splitlines()) == 7, run.stdout
        right = subprocess.run(
            [sys.executable, "-I", str(tools / "check.py")],
            capture_output=True,
            text=True,
            env=env,
            check=False,
        )
        assert right.returncode == 0, right.stdout + right.stderr
        assert "1 accepted cases whose written breaks" in right.stdout, right.stdout
        shutil.rmtree(self.cases)
        shutil.copytree(out, self.cases)
        wrong = subprocess.run(
            [sys.executable, "-I", str(tools / "check.py")],
            capture_output=True,
            text=True,
            env=env,
            check=False,
        )
        assert wrong.returncode == 1, wrong.stdout

    def test_write_without_check(self) -> None:
        tools = self.tmp / "bare"
        tools.mkdir()
        shutil.copy2(HERE / "ltr8cases.py", tools / "ltr8cases.py")
        run = subprocess.run(
            [
                sys.executable,
                "-I",
                str(tools / "ltr8cases.py"),
                "plant",
                "--kind",
                "write",
                "--cases",
                str(self.cases),
                "--out",
                str(self.tmp / "x"),
            ],
            capture_output=True,
            text=True,
            check=False,
            env={"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"},
        )
        assert run.returncode == 1
        assert "needs the hub's check.py" in run.stderr, run.stderr


class TestMain(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="ltr8cases-main-"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp)

    def run_check(self, hub: Hub, hub_faults: list[str] | None) -> tuple[int, str]:
        cases = hub.write(self.tmp / "hub")
        out = io.StringIO()
        with contextlib.redirect_stdout(out), self.assertRaises(SystemExit) as end:  # noqa: PT027
            lc.main_check(SPEC, cases, None, hub_faults)
        return end.exception.code or 0, out.getvalue().splitlines()[-1]

    def test_main_check_prints_and_exits(self) -> None:
        assert self.run_check(Hub(), None) == (0, "5 files, 40 cases: no fault of the shared check")
        assert self.run_check(Hub(), []) == (0, "5 files, 40 cases: no fault")

    def test_main_check_with_the_hub_faults(self) -> None:
        """A hub's own faults, given, make the run fail and the summary say so, though the shared
        check found none; without them the summary names the shared check, whose verdict it is."""
        said = "5 files, 40 cases: FAULTS, 2 of the hub's and 0 of the shared"
        assert self.run_check(Hub(), ["one", "two"]) == (1, said)
        wrong = Hub()
        setting("w.v-ok", "written", "abcdefghij")(wrong)
        said = "5 files, 40 cases: FAULTS, 1 of the hub's and 1 of the shared"
        assert self.run_check(wrong, ["one"]) == (1, said)
        assert self.run_check(wrong, None) == (1, "5 files, 40 cases: FAULTS of the shared check")
        assert self.run_check(wrong, []) == (
            1,
            "5 files, 40 cases: FAULTS, 0 of the hub's and 1 of the shared",
        )


if __name__ == "__main__":
    unittest.main()

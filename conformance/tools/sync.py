"""Writes the shared case format into each hub found in the directory of hubs: ``ltr8cases.py``
and ``ruff.toml`` into its ``conformance/tools/``, and the contract of ``docs/case-format.md``,
between its markers, into the same markers of its ``conformance/cases/README.md``.

usage: sync.py [--check] [HUB ...]

The directory of hubs is the one ``LTR8_HUBS`` names, or ``hubs`` beside this repository. A hub
that is not in it is skipped where no hub is named, and is a fault where it is named. A run that
finds no hub at all is a fault, so that a check of nothing does not pass.

With ``--check`` it writes nothing, and exits 1 where a hub's copy differs. A hub whose README holds
no markers is reported, never written: the hub's own sections are its own.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
HUBS = (
    "ltr8-bytes",
    "ltr8-datetime",
    "ltr8-http",
    "ltr8-http-structured-fields",
    "ltr8-internet",
    "ltr8-jsonpointer",
    "ltr8-number",
    "ltr8-unicode-identifier",
    "ltr8-unicode-units",
    "ltr8-uuid",
)
HUBS_VARIABLE = "LTR8_HUBS"
SHARED = ("ltr8cases.py", "ruff.toml")
BEGIN = "<!-- common: begin -->"
END = "<!-- common: end -->"


def contract() -> str:
    text = (ROOT / "docs" / "case-format.md").read_text(encoding="utf-8")
    start = text.index(BEGIN)
    return text[start : text.index(END) + len(END)]


def with_contract(readme: str, common: str) -> str | None:
    if BEGIN not in readme or END not in readme:
        return None
    start = readme.index(BEGIN)
    return readme[:start] + common + readme[readme.index(END) + len(END) :]


def hubs_directory() -> Path:
    """Where the hubs are: the directory the variable names, or ``hubs`` beside this repository."""
    named = os.environ.get(HUBS_VARIABLE)
    return Path(named).resolve() if named else ROOT.parent / "hubs"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true")
    parser.add_argument("hubs", nargs="*")
    args = parser.parse_args()
    common = contract()
    directory = hubs_directory()
    faults = []
    found = 0
    for name in args.hubs or HUBS:
        hub = directory / name
        if not hub.is_dir():
            if args.hubs:
                faults.append(f"{name}: not in {directory}")
            else:
                print(f"{name}: not in {directory}, skipped")
            continue
        found += 1
        for shared in SHARED:
            copy = hub / "conformance" / "tools" / shared
            content = (HERE / shared).read_bytes()
            if not copy.exists() or copy.read_bytes() != content:
                if args.check:
                    faults.append(f"{name}: conformance/tools/{shared} differs")
                else:
                    copy.parent.mkdir(parents=True, exist_ok=True)
                    copy.write_bytes(content)
                    print(f"{name}: wrote conformance/tools/{shared}")
        readme = hub / "conformance" / "cases" / "README.md"
        if not readme.exists():
            faults.append(f"{name}: no conformance/cases/README.md")
            continue
        current = readme.read_text(encoding="utf-8")
        synced = with_contract(current, common)
        if synced is None:
            faults.append(f"{name}: conformance/cases/README.md holds no {BEGIN} ... {END}")
        elif synced != current:
            if args.check:
                faults.append(f"{name}: conformance/cases/README.md's contract differs")
            else:
                readme.write_text(synced, encoding="utf-8")
                print(f"{name}: wrote the contract into conformance/cases/README.md")
    if not found:
        faults.append(
            f"no hub in {directory}: {HUBS_VARIABLE} names the directory that holds the hubs"
        )
    for fault in faults:
        print(fault)
    sys.exit(1 if faults else 0)


if __name__ == "__main__":
    main()

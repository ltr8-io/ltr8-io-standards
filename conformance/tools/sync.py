"""Writes the shared case format into each hub found as a sibling directory: ``ltr8cases.py`` and
``ruff.toml`` into its ``conformance/tools/``, and the contract of ``docs/case-format.md``, between
its markers, into the same markers of its ``conformance/cases/README.md``.

usage: sync.py [--check] [HUB ...]

With ``--check`` it writes nothing, and exits 1 where a hub's copy differs. A hub whose README holds
no markers is reported, never written: the hub's own sections are its own.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
HUBS = (
    "ltr8-bytes",
    "ltr8-datetime",
    "ltr8-http",
    "ltr8-internet",
    "ltr8-jsonpointer",
    "ltr8-number",
    "ltr8-unicode-identifier",
    "ltr8-unicode-units",
    "ltr8-uuid",
)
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


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true")
    parser.add_argument("hubs", nargs="*", default=list(HUBS))
    args = parser.parse_args()
    common = contract()
    faults = []
    for name in args.hubs:
        hub = ROOT.parent / name
        if not hub.is_dir():
            print(f"{name}: no sibling directory, skipped")
            continue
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
    for fault in faults:
        print(fault)
    sys.exit(1 if faults else 0)


if __name__ == "__main__":
    main()

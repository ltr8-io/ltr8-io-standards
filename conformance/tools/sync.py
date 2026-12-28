"""Writes the shared case format into each hub found in the directory of hubs: ``ltr8cases.py``
and ``ruff.toml`` into its ``conformance/tools/``, and the contract, between its markers, into the
same markers of its ``conformance/cases/README.md``.

usage: sync.py [--check] [HUB ...]

The version a hub is given is the one its README states, on its line before the contract: ``The
cases are written to version N of the case format.`` The current version's contract is in
``docs/case-format.md`` and its code is ``ltr8cases.py`` beside this file. An older version that a
hub is still written to is kept in ``conformance/versions/N/``: its ``contract.md`` and its
``ltr8cases.py``, byte for byte as they were. A hub moves to the current version when its README's
line says so and this writes it. A hub whose README states no version, or one that is neither the
current one nor kept, is a fault, and so is a README holding a carriage return. A kept version
whose code or contract states another version than its directory's name is a fault too.

The directory of hubs is the one ``LTR8_HUBS`` names, or ``hubs`` beside this repository. A hub
that is not in it is skipped where no hub is named, and is a fault where it is named. A run that
finds no hub at all is a fault, so that a check of nothing does not pass.

With ``--check`` it writes nothing, and exits 1 where a hub's copy differs. A hub whose README holds
no markers is reported, never written: the hub's own sections are its own.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
VERSIONS = ROOT / "conformance" / "versions"
HUBS = (
    "ltr8-bytes",
    "ltr8-datetime",
    "ltr8-http",
    "ltr8-http-structuredfields",
    "ltr8-internet",
    "ltr8-jsonpointer",
    "ltr8-number",
    "ltr8-unicode-identifier",
    "ltr8-unicode-units",
    "ltr8-uuid",
)
HUBS_VARIABLE = "LTR8_HUBS"
CODE = "ltr8cases.py"
RUFF = "ruff.toml"
BEGIN = "<!-- common: begin -->"
END = "<!-- common: end -->"
VERSION_LINE = re.compile(r"^The cases are written to version ([1-9][0-9]*) of the case format\.$")
CODE_VERSION = re.compile(r"^VERSION = ([1-9][0-9]*)$", re.MULTILINE)
CONTRACT_VERSION = re.compile(r"^This is version ([1-9][0-9]*) of the case format\.", re.MULTILINE)


def span(text: str) -> tuple[int, int] | None:
    """Where the contract is within a text: from the start of the one line that is its first
    marker to the end of the one line that is its last, after it. A marker quoted within a line
    is no marker. None where either is not one whole line, once, or the last is before the
    first."""
    lines = text.split("\n")
    if lines.count(BEGIN) != 1 or lines.count(END) != 1:
        return None
    first, last = lines.index(BEGIN), lines.index(END)
    if first > last:
        return None
    start = sum(len(line) + 1 for line in lines[:first])
    return start, sum(len(line) + 1 for line in lines[:last]) + len(END)


def block(text: str) -> str:
    """The contract within a text: from its first marker to its last, both held."""
    found = span(text)
    if found is None:
        raise ValueError(f"no one line {BEGIN} before one line {END}")
    return text[found[0] : found[1]]


def contract() -> str:
    return block((ROOT / "docs" / "case-format.md").read_text(encoding="utf-8"))


def current() -> int:
    """The current version: the one ``ltr8cases.py`` checks and the contract states, which must
    agree."""
    code = CODE_VERSION.search((HERE / CODE).read_text(encoding="utf-8"))
    stated = CONTRACT_VERSION.search(contract())
    if code is None or stated is None or code[1] != stated[1]:
        sys.exit(f"{CODE} and docs/case-format.md state different versions, or none")
    return int(code[1])


def shared(version: int, latest: int) -> tuple[bytes, str] | str:
    """The code and the contract of a version: the current one's, or an older one kept; where the
    version is neither, or a kept one states another version, what is wrong."""
    if version == latest:
        return (HERE / CODE).read_bytes(), contract()
    kept = VERSIONS / str(version)
    if not (kept / CODE).is_file() or not (kept / "contract.md").is_file():
        return f"version {version} is neither the current {latest} nor kept"
    code = (kept / CODE).read_bytes()
    common = block((kept / "contract.md").read_text(encoding="utf-8"))
    in_code = CODE_VERSION.search(code.decode("utf-8"))
    in_contract = CONTRACT_VERSION.search(common)
    for where, found in ((CODE, in_code), ("contract.md", in_contract)):
        if found is None or int(found[1]) != version:
            stated = found[1] if found else "none"
            return f"conformance/versions/{version}/{where} states version {stated}, not {version}"
    return code, common


def stated_version(readme: str) -> int | None:
    """The version a hub's README states on its one line before the contract; None where it states
    none, or more than one."""
    found = span(readme)
    head = readme[: found[0]] if found else readme
    found = [int(m[1]) for m in map(VERSION_LINE.match, head.splitlines()) if m]
    return found[0] if len(found) == 1 else None


def with_contract(readme: str, common: str) -> str | None:
    found = span(readme)
    if found is None:
        return None
    return readme[: found[0]] + common + readme[found[1] :]


def hubs_directory() -> Path:
    """Where the hubs are: the directory the variable names, or ``hubs`` beside this repository."""
    named = os.environ.get(HUBS_VARIABLE)
    return Path(named).resolve() if named else ROOT.parent / "hubs"


def sync_hub(name: str, hub: Path, latest: int, check: bool, faults: list[str]) -> None:
    readme = hub / "conformance" / "cases" / "README.md"
    if not readme.exists():
        faults.append(f"{name}: no conformance/cases/README.md")
        return
    raw = readme.read_bytes()
    if b"\r" in raw:
        faults.append(f"{name}: conformance/cases/README.md holds a carriage return")
        return
    current_readme = raw.decode("utf-8")
    version = stated_version(current_readme)
    if version is None:
        faults.append(f"{name}: conformance/cases/README.md states no one version before {BEGIN}")
        return
    found = shared(version, latest)
    if isinstance(found, str):
        faults.append(f"{name}: {found}")
        return
    code, common = found
    print(f"{name}: version {version}")
    for target, content in ((CODE, code), (RUFF, (HERE / RUFF).read_bytes())):
        copy = hub / "conformance" / "tools" / target
        if not copy.exists() or copy.read_bytes() != content:
            if check:
                faults.append(
                    f"{name}: conformance/tools/{target} differs from version {version}'s"
                )
            else:
                copy.parent.mkdir(parents=True, exist_ok=True)
                copy.write_bytes(content)
                print(f"{name}: wrote conformance/tools/{target}")
    synced = with_contract(current_readme, common)
    if synced is None:
        faults.append(
            f"{name}: conformance/cases/README.md holds no one line {BEGIN} before one line {END}"
        )
    elif synced != current_readme:
        if check:
            faults.append(
                f"{name}: conformance/cases/README.md's contract differs from version {version}'s"
            )
        else:
            readme.write_bytes(synced.encode("utf-8"))
            print(f"{name}: wrote version {version}'s contract into conformance/cases/README.md")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true")
    parser.add_argument("hubs", nargs="*")
    args = parser.parse_args()
    latest = current()
    directory = hubs_directory()
    faults: list[str] = []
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
        sync_hub(name, hub, latest, args.check, faults)
    if not found:
        faults.append(
            f"no hub in {directory}: {HUBS_VARIABLE} names the directory that holds the hubs"
        )
    for fault in faults:
        print(fault)
    sys.exit(1 if faults else 0)


if __name__ == "__main__":
    main()

"""Tests of ``sync.py``: run on copies of a small hub, in a directory of its own, against a copy of
this repository's contract, code and versions kept.

Run from ``conformance/tools``: ``python3 -m unittest``.
"""

from __future__ import annotations

import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
CURRENT = int(re.search(r"^VERSION = (\d+)$", (HERE / "ltr8cases.py").read_text(), re.M)[1])
KEPT = sorted(int(p.name) for p in (ROOT / "conformance" / "versions").iterdir() if p.is_dir())
OLD = KEPT[0]
HUB = "ltr8-uuid"
BEGIN = "<!-- common: begin -->"
END = "<!-- common: end -->"


def line(version: int | str) -> str:
    return f"The cases are written to version {version} of the case format."


def readme(version: int | str) -> str:
    return f"# Cases\n\n{line(version)}\n\n{BEGIN}\nnot yet synced\n{END}\n\n## The hub's own\n"


class Sync(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="sync-test-"))
        self.repo = self.tmp / "repo"
        tools = self.repo / "conformance" / "tools"
        tools.mkdir(parents=True)
        for name in ("sync.py", "ltr8cases.py", "ruff.toml"):
            shutil.copy2(HERE / name, tools / name)
        (self.repo / "docs").mkdir()
        shutil.copy2(ROOT / "docs" / "case-format.md", self.repo / "docs" / "case-format.md")
        shutil.copytree(ROOT / "conformance" / "versions", self.repo / "conformance" / "versions")
        self.hubs = self.tmp / "hubs"
        self.hub = self.hubs / HUB
        self.make(readme(CURRENT))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp)

    def make(self, text: str) -> None:
        if self.hub.exists():
            shutil.rmtree(self.hub)
        (self.hub / "conformance" / "cases").mkdir(parents=True)
        (self.hub / "conformance" / "tools").mkdir()
        self.readme_path.write_bytes(text.encode("utf-8"))

    @property
    def readme_path(self) -> Path:
        return self.hub / "conformance" / "cases" / "README.md"

    def snapshot(self) -> dict[str, str]:
        return {
            str(p.relative_to(self.hubs)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(self.hubs.rglob("*"))
            if p.is_file()
        }

    def run_sync(self, *args: str) -> tuple[int, str]:
        done = subprocess.run(
            [sys.executable, "-I", str(self.repo / "conformance" / "tools" / "sync.py"), *args],
            capture_output=True,
            text=True,
            check=False,
            env={"LTR8_HUBS": str(self.hubs), "PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin"},
        )
        return done.returncode, done.stdout + done.stderr

    def check_only(self, *args: str) -> tuple[int, str]:
        """``--check``, which must write nothing."""
        before = self.snapshot()
        code, out = self.run_sync("--check", *args)
        assert self.snapshot() == before, "--check wrote"
        return code, out

    def refused(self, expected: str) -> None:
        """Both ``--check`` and a write exit 1 with ``expected``, and the write changes nothing."""
        code, out = self.check_only(HUB)
        assert code == 1, out
        assert expected in out, (expected, out)
        before = self.snapshot()
        code, out = self.run_sync(HUB)
        assert code == 1, out
        assert expected in out, (expected, out)
        assert self.snapshot() == before, "a refused hub was written"

    def test_current(self) -> None:
        code, out = self.check_only(HUB)
        assert code == 1, out
        assert f"{HUB}: conformance/tools/ltr8cases.py differs from version {CURRENT}'s" in out
        before = self.snapshot()
        code, out = self.run_sync(HUB)
        assert code == 0, out
        changed = {k for k, v in self.snapshot().items() if before.get(k) != v}
        assert changed == {
            f"{HUB}/conformance/cases/README.md",
            f"{HUB}/conformance/tools/ltr8cases.py",
            f"{HUB}/conformance/tools/ruff.toml",
        }, changed
        assert (self.hub / "conformance/tools/ltr8cases.py").read_bytes() == (
            HERE / "ltr8cases.py"
        ).read_bytes()
        text = self.readme_path.read_text("utf-8")
        assert text.startswith(f"# Cases\n\n{line(CURRENT)}\n\n{BEGIN}\n## The version\n")
        assert text.endswith(f"{END}\n\n## The hub's own\n")
        code, out = self.check_only(HUB)
        assert code == 0, out
        assert f"{HUB}: version {CURRENT}" in out

    def test_quoted_marker(self) -> None:
        """A marker quoted within a line, before the contract or after it, is no marker: the sync
        replaces the contract between the lines that are markers, and keeps the quotes."""
        before_line = f"The contract runs from `{BEGIN}` to `{END}`."
        after_line = f"It ends at `{END}`, before `{BEGIN}`."
        self.make(readme(CURRENT).replace(f"{BEGIN}\n", f"{before_line}\n\n{BEGIN}\n"))
        self.readme_path.write_text(
            self.readme_path.read_text("utf-8") + after_line + "\n", "utf-8"
        )
        code, out = self.run_sync(HUB)
        assert code == 0, out
        text = self.readme_path.read_text("utf-8")
        assert f"{line(CURRENT)}\n\n{before_line}\n\n{BEGIN}\n## The version\n" in text, text[:300]
        assert text.endswith(f"{END}\n\n## The hub's own\n{after_line}\n"), text[-300:]
        assert "not yet synced" not in text
        code, out = self.check_only(HUB)
        assert code == 0, out

    def test_kept(self) -> None:
        self.make(readme(OLD))
        code, out = self.run_sync(HUB)
        assert code == 0, out
        kept = ROOT / "conformance" / "versions" / str(OLD)
        assert (self.hub / "conformance/tools/ltr8cases.py").read_bytes() == (
            kept / "ltr8cases.py"
        ).read_bytes()
        contract = kept / "contract.md"
        assert contract.read_text("utf-8") in self.readme_path.read_text("utf-8")
        code, out = self.check_only(HUB)
        assert code == 0, out
        assert f"{HUB}: version {OLD}" in out

    def test_moved(self) -> None:
        self.make(readme(OLD))
        assert self.run_sync(HUB)[0] == 0
        self.readme_path.write_text(
            self.readme_path.read_text("utf-8").replace(line(OLD), line(CURRENT)), "utf-8"
        )
        code, out = self.check_only(HUB)
        assert code == 1, out
        assert f"ltr8cases.py differs from version {CURRENT}'s" in out, out
        assert f"README.md's contract differs from version {CURRENT}'s" in out, out
        assert self.run_sync(HUB)[0] == 0
        assert self.check_only(HUB)[0] == 0
        self.readme_path.write_text(
            self.readme_path.read_text("utf-8").replace(line(CURRENT), line(OLD)), "utf-8"
        )
        code, out = self.check_only(HUB)
        assert code == 1, out
        assert f"ltr8cases.py differs from version {OLD}'s" in out, out

    def test_no_one_version(self) -> None:
        wrong = {
            "missing": readme(CURRENT).replace(line(CURRENT) + "\n", ""),
            "doubled": readme(CURRENT).replace(line(CURRENT), line(CURRENT) + "\n" + line(CURRENT)),
            "two versions": readme(CURRENT).replace(
                line(CURRENT), line(CURRENT) + "\n" + line(OLD)
            ),
            "no full stop": readme(CURRENT).replace(line(CURRENT), line(CURRENT)[:-1]),
            "a trailing space": readme(CURRENT).replace(line(CURRENT), line(CURRENT) + " "),
            "a leading zero": readme(f"0{CURRENT}"),
            "zero": readme(0),
            "within the contract": readme(CURRENT)
            .replace(line(CURRENT) + "\n", "")
            .replace(BEGIN, BEGIN + "\n" + line(CURRENT)),
            "after the contract": readme(CURRENT)
            .replace(line(CURRENT) + "\n", "")
            .replace(END, END + "\n\n" + line(CURRENT)),
        }
        for name, text in wrong.items():
            with self.subTest(name):
                self.make(text)
                self.refused(f"{HUB}: conformance/cases/README.md states no one version before")

    def test_neither_current_nor_kept(self) -> None:
        for version in (1, CURRENT + 1, 99):
            with self.subTest(version):
                self.make(readme(version))
                self.refused(f"version {version} is neither the current {CURRENT} nor kept")

    def test_kept_moved_away(self) -> None:
        shutil.rmtree(self.repo / "conformance" / "versions" / str(OLD))
        self.make(readme(OLD))
        self.refused(f"version {OLD} is neither the current {CURRENT} nor kept")

    def test_kept_states_another(self) -> None:
        kept = self.repo / "conformance" / "versions" / str(OLD)
        self.make(readme(OLD))
        code = kept / "ltr8cases.py"
        original = code.read_text("utf-8")
        code.write_text(original.replace(f"\nVERSION = {OLD}\n", "\nVERSION = 9\n"), "utf-8")
        self.refused(f"conformance/versions/{OLD}/ltr8cases.py states version 9, not {OLD}")
        code.write_text(original, "utf-8")
        contract = kept / "contract.md"
        contract.write_text(
            contract.read_text("utf-8").replace(
                f"This is version {OLD} of the case format.",
                "This is version 8 of the case format.",
            ),
            "utf-8",
        )
        self.refused(f"conformance/versions/{OLD}/contract.md states version 8, not {OLD}")

    def test_versions_disagree(self) -> None:
        code = self.repo / "conformance" / "tools" / "ltr8cases.py"
        code.write_text(
            code.read_text("utf-8").replace(f"\nVERSION = {CURRENT}\n", "\nVERSION = 9\n"), "utf-8"
        )
        self.refused("ltr8cases.py and docs/case-format.md state different versions, or none")

    def test_no_markers(self) -> None:
        """The README is reported and never written; the tools are written as for any hub."""
        self.make(readme(CURRENT).replace(END, ""))
        expected = (
            f"{HUB}: conformance/cases/README.md holds no one line {BEGIN} before one line {END}"
        )
        code, out = self.check_only(HUB)
        assert code == 1, out
        assert expected in out, out
        before = self.readme_path.read_bytes()
        code, out = self.run_sync(HUB)
        assert code == 1, out
        assert expected in out, out
        assert self.readme_path.read_bytes() == before

    def test_markers_not_one_line_each(self) -> None:
        """Markers given twice, in the wrong order, or only quoted within a line, are reported,
        and the README is never written; the tools are written as for any hub."""
        expected = (
            f"{HUB}: conformance/cases/README.md holds no one line {BEGIN} before one line {END}"
        )
        twice = readme(CURRENT) + f"{BEGIN}\nagain\n{END}\n"
        swapped = readme(CURRENT).replace(BEGIN, "@@").replace(END, BEGIN).replace("@@", END)
        quoted = readme(CURRENT).replace(f"{BEGIN}\n", f"From `{BEGIN}`:\n")
        for text in (twice, swapped, quoted):
            with self.subTest(text=text):
                self.make(text)
                code, out = self.check_only(HUB)
                assert code == 1, out
                assert expected in out, out
                before = self.readme_path.read_bytes()
                code, out = self.run_sync(HUB)
                assert code == 1, out
                assert expected in out, out
                assert self.readme_path.read_bytes() == before

    def test_carriage_return(self) -> None:
        self.make(readme(CURRENT).replace("\n", "\r\n"))
        self.refused(f"{HUB}: conformance/cases/README.md holds a carriage return")

    def test_no_readme(self) -> None:
        self.readme_path.unlink()
        self.refused(f"{HUB}: no conformance/cases/README.md")

    def test_named_hub_absent(self) -> None:
        code, out = self.check_only("ltr8-nothing")
        assert code == 1, out
        assert "ltr8-nothing: not in" in out, out

    def test_no_hub(self) -> None:
        shutil.rmtree(self.hub)
        code, out = self.check_only()
        assert code == 1, out
        assert "no hub in" in out, out
        assert f"{HUB}: not in" in out, out

    def test_every_hub_found(self) -> None:
        """Without a hub named, each one present is synced and each absent one skipped."""
        code, out = self.run_sync()
        assert code == 0, out
        assert f"{HUB}: version {CURRENT}" in out, out
        assert "ltr8-bytes: not in" in out, out
        assert self.check_only()[0] == 0


if __name__ == "__main__":
    unittest.main()

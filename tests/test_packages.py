"""Exercise real builds in a scratch checkout without touching installed skills."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        shutil.copytree(ROOT / "scripts", self.root / "scripts")
        shutil.copy(ROOT / "峰哥答疑单片机嵌入式-SKILL.md", self.root)
        shutil.copy(ROOT / "LICENSE", self.root)
        self.dist = self.root / "dist"

    def build(self):
        subprocess.run([sys.executable, "scripts/build_skill.py"], cwd=self.root,
                       check=True, stdout=subprocess.DEVNULL)
        archives = {p.name: p.read_bytes() for p in self.dist.glob("*.zip")}
        self.assertEqual(len(archives), 3)
        return archives

    def test_rebuild_ignores_stale_files(self):
        original = self.build()
        for parent in (self.root / "skills", self.dist / "workbuddy"):
            for entry in parent.glob("*/SKILL.md"):
                entry.with_name("local-notes.txt").write_text("not for release")
        rebuilt = self.build()
        for name in original:
            with self.subTest(name=name):
                with zipfile.ZipFile(self.dist / name) as archive:
                    self.assertFalse(any(n.endswith("local-notes.txt") for n in archive.namelist()))
                self.assertTrue(original[name] == rebuilt[name], name)

    def test_rebuild_ignores_filesystem_metadata(self):
        original = self.build()
        for entry in self.root.rglob("SKILL.md"):
            entry.chmod(0o600)
            os.utime(entry, (1000000000, 1000000000))
        rebuilt = self.build()
        for name in original:
            self.assertTrue(original[name] == rebuilt[name], name)

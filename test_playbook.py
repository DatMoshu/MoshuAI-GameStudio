"""Keep the prompt library usable without requiring an agent runtime."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parent


class PlaybookTests(unittest.TestCase):
    def test_guides_link_to_local_files(self):
        for path in [*ROOT.glob("*.md"), *(ROOT / "agents").glob("*.md")]:
            for dest in re.findall(r"\]\(([^\s)]+)\)", path.read_text(encoding="utf8")):
                if not dest.startswith("https://"):
                    self.assertTrue((path.parent / dest).is_file(), (path, dest))

    def test_command_routes(self):
        commands = ROOT / ".claude" / "commands"
        playbook = (ROOT / "STUDIO.md").read_text(encoding="utf8")
        paths = list(commands.glob("*.md"))
        self.assertTrue(paths)
        for path in paths:
            text = path.read_text(encoding="utf8")
            route, = re.findall(r"\.claude/skills/[a-z0-9-]+/SKILL.md", text)
            skill = (ROOT / route).read_text(encoding="utf8")
            self.assertIn("## " + path.stem + "\n", skill)
            self.assertIn(path.relative_to(ROOT).as_posix(), playbook)
            self.assertIn(route, playbook)
        for path in (ROOT / ".claude" / "agents").glob("*.md"):
            self.assertIn(path.relative_to(ROOT).as_posix(), playbook)
            self.assertIn("name: " + path.stem + "\n", path.read_text(encoding="utf8"))

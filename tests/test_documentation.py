import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
DEVELOPMENT = ROOT / "docs" / "development.md"
SUBMODULE_PATHS = set(
    re.findall(
        r"^\s*path\s*=\s*(\S+)\s*$",
        (ROOT / ".gitmodules").read_text(encoding="utf-8"),
        re.MULTILINE,
    )
)

LICENSE_BLOCK = """## Acknowledgements & License

Made with ❤️, lots of ☕️, and lack of 🛌

Hardware & Documentation published under CreativeCommons BY-SA 4.0

[![Creative Commons License](https://i.creativecommons.org/l/by-sa/4.0/88x31.png)](http://creativecommons.org/licenses/by-sa/4.0/)
[Creative Commons Attribution-ShareAlike 4.0 International License](LICENSE).

Software published under GNU AGPLv3

[![License: AGPL v3](https://www.gnu.org/graphics/agplv3-155x51.png)](https://www.gnu.org/licenses/agpl-3.0.en.html)
[GNU AGPLv3](LICENSE.software)"""


def documentation_files():
    return [README, *sorted((ROOT / "docs").glob("*.md"))]


def local_destination(source, target):
    target = target.strip()
    if target.startswith("<") and ">" in target:
        target = target[1 : target.index(">")]
    else:
        target = target.split(maxsplit=1)[0]
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc:
        return None
    if not parsed.path:
        return source.resolve()
    candidate = (source.parent / unquote(parsed.path)).resolve()
    try:
        candidate.relative_to(ROOT.resolve())
    except ValueError:
        raise AssertionError(
            f"{source.relative_to(ROOT)}: use an absolute GitHub URL for "
            f"cross-repository link {target!r}"
        )
    return candidate


class DocumentationTests(unittest.TestCase):
    def test_required_guides_exist(self):
        for path in (README, DEVELOPMENT, ROOT / "LICENSE", ROOT / "LICENSE.software"):
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertTrue(path.is_file(), path)

    def test_local_markdown_links_resolve(self):
        pattern = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
        for source in documentation_files():
            for target in pattern.findall(source.read_text(encoding="utf-8")):
                with self.subTest(source=source.relative_to(ROOT), target=target):
                    destination = local_destination(source, target)
                    if destination is None or destination.exists():
                        continue
                    relative = destination.relative_to(ROOT.resolve()).as_posix()
                    self.assertIn(
                        relative,
                        SUBMODULE_PATHS,
                        f"Missing link target and not a declared submodule: {destination}",
                    )

    def test_acknowledgements_and_license_are_unchanged(self):
        self.assertEqual(README.read_text(encoding="utf-8").count(LICENSE_BLOCK), 1)

    def test_hardware_repository_is_not_given_new_guides(self):
        readme = README.read_text(encoding="utf-8")
        hardware_row = next(
            line for line in readme.splitlines() if line.startswith("| [Waffle_hw]")
        )
        self.assertTrue(hardware_row.endswith("| — |"))
        self.assertIn("`Waffle_hw` is not changed", DEVELOPMENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()

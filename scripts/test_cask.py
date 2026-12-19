import unittest

from cask import cask

SUMS = "a" * 64 + "  Bobine-9.9.9.dmg\n" + "b" * 64 + "  Bobine-Setup-9.9.9.exe\n" + "c" * 64 + "  Bobine-Intel-9.9.9.dmg\n"


class CaskTests(unittest.TestCase):
    def test_version_and_digest_come_from_the_release(self):
        text = cask(SUMS, "V9.9.9")
        self.assertIn('version "9.9.9"', text)
        self.assertIn(f'sha256 arm:   "{"a" * 64}",\n         intel: "{"c" * 64}"', text)
        self.assertIn('arch arm: "", intel: "-Intel"', text)
        self.assertIn('url "https://packages.bobine.fit/dl/homebrew/V#{version}/Bobine#{arch}-#{version}.dmg"', text)
        self.assertIn('url "https://github.com/FantasmaGlad/Bobine/releases"', text)
        self.assertNotIn("depends_on arch", text)

    def test_macos_11_is_the_floor(self):
        self.assertIn('depends_on macos: ">= :big_sur"', cask(SUMS, "V9.9.9"))

    def test_command_is_linked(self):
        self.assertIn('binary "#{appdir}/Bobine.app/Contents/MacOS/BobineTray", target: "bobine"', cask(SUMS, "V9.9.9"))

    def test_rolling_tag_or_missing_image_is_refused(self):
        with self.assertRaises(SystemExit):
            cask(SUMS, "canary")
        with self.assertRaises(SystemExit):
            cask("b" * 64 + "  Bobine-Setup-9.9.9.exe\n", "V9.9.9")
        with self.assertRaises(SystemExit):
            cask("a" * 64 + "  Bobine-9.9.9.dmg\n", "V9.9.9")


if __name__ == "__main__":
    unittest.main()

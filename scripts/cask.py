#!/usr/bin/env python3
"""Écrit le cask Bobine d'une release Stable à partir de son SHA256SUMS.

Usage : cask.py <SHA256SUMS> <tag Vx.y.z>              (cask bobine, sur stdout)
"""
import re
import sys
from pathlib import Path


def cask(sums_text: str, tag: str) -> str:
    if not re.fullmatch(r"V\d+\.\d+\.\d+", tag):
        raise SystemExit(f"tag Stable attendu (Vx.y.z) : {tag}")
    version = tag[1:]
    digests = {name: None for name in (f"Bobine-{version}.dmg", f"Bobine-Intel-{version}.dmg")}
    for line in sums_text.splitlines():
        match = re.fullmatch(r"([0-9a-fA-F]{64}) [ *](\S+)", line.strip())
        if match and match.group(2) in digests:
            digests[match.group(2)] = match.group(1).lower()
    missing = [name for name, digest in digests.items() if digest is None]
    if missing:
        raise SystemExit(f"{', '.join(missing)} absent de SHA256SUMS")
    arm, intel = digests.values()
    return f'''cask "bobine" do
  arch arm: "", intel: "-Intel"

  version "{version}"
  sha256 arm:   "{arm}",
         intel: "{intel}"

  url "https://packages.bobine.fit/dl/homebrew/V#{{version}}/Bobine#{{arch}}-#{{version}}.dmg"
  name "Bobine"
  desc "Offline-first video playout for gyms and studios"
  homepage "https://bobine.fit"

  livecheck do
    url "https://github.com/FantasmaGlad/Bobine/releases"
    strategy :github_latest
  end

  app "Bobine.app"
  binary "#{{appdir}}/Bobine.app/Contents/MacOS/BobineTray", target: "bobine"
end
'''


if __name__ == "__main__":
    if len(sys.argv) == 3:
        sys.stdout.write(cask(Path(sys.argv[1]).read_text(encoding="utf-8"), sys.argv[2]))
    else:
        raise SystemExit(__doc__)

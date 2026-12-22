cask "bobine" do
  arch arm: "", intel: "-Intel"

  version "7.1.1"
  sha256 arm:   "5bbb5989a974132f8c6029dbdf01bb7f7e654ae976b22d3cf723897086013bf8",
         intel: "2c3d745c4800680189163e0eceec12bdbfb2dd19e4d54d6404619be0985ccf99"

  url "https://packages.bobine.fit/dl/homebrew/V#{version}/Bobine#{arch}-#{version}.dmg"
  name "Bobine"
  desc "Offline-first video playout for gyms and studios"
  homepage "https://bobine.fit"

  livecheck do
    url "https://github.com/FantasmaGlad/Bobine/releases"
    strategy :github_latest
  end

  depends_on macos: ">= :big_sur"

  app "Bobine.app"
  binary "#{appdir}/Bobine.app/Contents/MacOS/BobineTray", target: "bobine"
end

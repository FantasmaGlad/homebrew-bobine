cask "bobine" do
  version "6.0.0"
  sha256 "25ab8c6848d35065765f7162480c1c982b3ccca58d84e9b4351980ea7a17e750"

  url "https://packages.bobine.fit/dl/homebrew/V#{version}/Bobine-#{version}.dmg"
  name "Bobine"
  desc "Offline-first video playout for gyms and studios"
  homepage "https://bobine.fit"

  livecheck do
    url "https://github.com/FantasmaGlad/Bobine/releases"
    strategy :github_latest
  end

  depends_on arch: :arm64

  app "Bobine.app"
  binary "#{appdir}/Bobine.app/Contents/MacOS/BobineTray", target: "bobine"
end

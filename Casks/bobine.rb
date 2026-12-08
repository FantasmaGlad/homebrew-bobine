cask "bobine" do
  arch arm: "", intel: "-Intel"

  version "7.0.0"
  sha256 arm:   "6ff6674bd7d241eb6b87e49a16de03c28e416a5ae43263ffda0c09cd22efc241",
         intel: "62acedcd7589142165a9624a399c8525d722b343ef78a2985445d86df7258dc8"

  url "https://packages.bobine.fit/dl/homebrew/V#{version}/Bobine#{arch}-#{version}.dmg"
  name "Bobine"
  desc "Offline-first video playout for gyms and studios"
  homepage "https://bobine.fit"

  livecheck do
    url "https://github.com/FantasmaGlad/Bobine/releases"
    strategy :github_latest
  end

  app "Bobine.app"
  binary "#{appdir}/Bobine.app/Contents/MacOS/BobineTray", target: "bobine"
end

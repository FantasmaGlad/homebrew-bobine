cask "bobine" do
  arch arm: "", intel: "-Intel"

  version "7.1.0"
  sha256 arm:   "4aac5d3768857a87925138484272c81a5f910e43ac20e818089cc8da5ef9fef4",
         intel: "09d81d66b197a5ef9daf1d1978e8a29ffa942a9b24f696a9d623b9ca041a0a3e"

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

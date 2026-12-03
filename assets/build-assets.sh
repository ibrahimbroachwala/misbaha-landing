#!/usr/bin/env bash
# Rebuild screenshots, scenes, watch shots, icons and the hero video from the app repo.
# Needs macOS sips, cwebp and ffmpeg. Run from anywhere: bash assets/build-assets.sh
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
APP="${APP:-$HOME/Projects/My Tasbih Counter}"
SS="$APP/store/screenshots_v2"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

webp() { # src dst maxEdge quality
  sips -Z "$3" "$1" --out "$TMP/x.png" >/dev/null
  cwebp -quiet -q "$4" "$TMP/x.png" -o "$2"
}

# Store screenshots (1320x2868 -> 660x1434)
for f in 01-hero 02-scenes 03-ripple 04-personalize 05-stats 06-targets 07-collection 08-prime 09-reminder 10-watch; do
  webp "$SS/png/$f.png" "$HERE/shots/$f.webp" 1434 80
done

# Live prayer-time scenes (phone backgrounds)
for s in fajr dhuhr asr maghrib isha; do
  webp "$SS/src/scenes/$s-phone.png" "$HERE/scenes/$s.webp" 1300 74
done

# Watch and Wear OS
for f in 02-counter 03-round 01-list; do
  webp "$SS/png/watch/$f.png" "$HERE/watch/apple-$f.webp" 496 84
done
for f in 02-counter 07-istighfar; do
  webp "$SS/png/wear/$f.png" "$HERE/watch/wear-$f.webp" 454 84
done

# Bead and tassel art for the live counter (pearl, aqeeq, jade, amber, feroza, wood)
mkdir -p "$HERE/beads"
for b in 9:pearl 2:aqeeq 3:jade 4:amber 5:feroza 6:wood; do
  sips -Z 128 "$APP/assets/beads/${b%%:*}.png" --out "$TMP/b.png" >/dev/null
  cwebp -quiet -q 86 -alpha_q 90 "$TMP/b.png" -o "$HERE/beads/${b##*:}.webp"
done
for t in 11:gold 7:ivory 2:green 8:teal 10:brown; do
  sips -Z 220 "$APP/assets/tassels/${t%%:*}.png" --out "$TMP/t.png" >/dev/null
  cwebp -quiet -q 86 -alpha_q 90 "$TMP/t.png" -o "$HERE/beads/tassel-${t##*:}.webp"
done

# Icons
ICON="$APP/ios/Runner/Assets.xcassets/AppIcon.appiconset/Icon-App-1024x1024@1x.png"
sips -Z 512 "$ICON" --out "$HERE/icon-512.png" >/dev/null
sips -Z 180 "$ICON" --out "$HERE/apple-touch-icon.png" >/dev/null
sips -Z 48 "$ICON" --out "$HERE/favicon-48.png" >/dev/null
webp "$ICON" "$HERE/icon-192.webp" 192 88

# Hero loop: live scenes, no text. 1600px wide, silent.
VID="$APP/store/creative_assets/png/header_21x9_3840x1646.mp4"
ffmpeg -loglevel error -y -i "$VID" -an -vf "scale=1600:-2,fps=24" -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 30 -preset slow -movflags +faststart "$HERE/hero.mp4"
ffmpeg -loglevel error -y -i "$VID" -an -vf "scale=1600:-2,fps=24" -c:v libvpx-vp9 -b:v 0 -crf 42 -row-mt 1 "$HERE/hero.webm"
ffmpeg -loglevel error -y -ss 2 -i "$VID" -frames:v 1 -vf "scale=1600:-2" "$TMP/poster.png"
cwebp -quiet -q 70 "$TMP/poster.png" -o "$HERE/hero-poster.webp"

echo "assets rebuilt"

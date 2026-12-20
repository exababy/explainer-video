#!/usr/bin/env bash
# Rebuilds the film: Turkish voiceover -> captions -> -14 LUFS mix -> 1080x1920 MP4.
# Usage: films/kebapci-yalcin-papercut/build.sh [--skip-tts]
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$(cd "$HERE/../.." && pwd)"
mkdir -p "$HERE/out"
if [ "${1:-}" != "--skip-tts" ]; then
  python3 "$HERE/tts.py" --script-file "$HERE/narration.txt" --voice tr-TR-AhmetNeural --rate=+0% \
    --out-wav "$HERE/out/voice.wav" --out-json "$HERE/out/captions.json"
  python3 "$HERE/tighten.py"
  python3 "$HERE/build-captions.py" > /dev/null
fi
cd "$ROOT"
node core/render/readcheck.mjs films/kebapci-yalcin-papercut/index.html --aspect both > "$HERE/out/readcheck.json"
node "$HERE/events.mjs" > "$HERE/out/events.json"
python3 core/audio/mix_master.py --duration 60 --bgm minimal_pad --bgm-gain 0.2 \
  --events-json "$HERE/out/events.json" --voice "$HERE/out/voice.wav" --out "$HERE/out/mix.wav"
node core/render/render-video.mjs films/kebapci-yalcin-papercut/index.html --aspect 9:16 --fps 30 \
  --audio "$HERE/out/mix.wav" --out "$HERE/out/kebapci-yalcin-papercut-9x16.mp4" \
  --poster "$HERE/out/poster.webp" --poster-time 8

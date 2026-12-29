#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/../.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
gjs -m tools/kitsune/preview.js "$tmp"
ffmpeg -loglevel error -y -framerate 20 -i "$tmp/%d.png" -filter_complex 'split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=bayer' -loop 0 docs/tea.gif

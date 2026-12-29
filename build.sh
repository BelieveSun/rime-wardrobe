#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 tools/package.py
mode=${1:-debug}
[[ "$mode" == themes ]] && exit 0
sdk=${ANDROID_HOME:?请设置 ANDROID_HOME}
export PATH="$sdk/build-tools/34.0.0:$PATH"
lib="$sdk/platforms/android-34/android.jar"
b=$(mktemp -d)
trap 'rm -rf "$b"' EXIT
mkdir "$b"/{classes,gen,dex}
aapt2 compile --dir android/res -o "$b/res.zip"
aapt2 link -I "$lib" --manifest android/AndroidManifest.xml -A dist/assets --java "$b/gen" -o "$b/base.apk" "$b/res.zip"
mapfile -t sources < <(find android/src "$b/gen" -name '*.java')
javac --release 8 -encoding UTF-8 -cp "$lib" -d "$b/classes" "${sources[@]}"
mapfile -t classes < <(find "$b/classes" -name '*.class')
d8 --min-api 24 --lib "$lib" --output "$b/dex" "${classes[@]}"
zip -jq "$b/base.apk" "$b/dex/classes.dex"
zipalign -f 4 "$b/base.apk" "$b/aligned.apk"
case "$mode" in
  debug)
    dir="${XDG_STATE_HOME:-$HOME/.local/state}/rime-wardrobe"
    mkdir -p "$dir"
    key="$dir/debug.keystore"
    if [[ ! -e "$key" ]]; then
      (umask 077; keytool -genkeypair -keystore "$key" -storepass android -alias localdebug -keyalg RSA -keysize 3072 -validity 3650 -dname 'CN=Rime Wardrobe Debug')
    fi
    opts=(--ks "$key" --ks-pass pass:android) ;;
  release)
    opts=(--ks "${WARDROBE_KEYSTORE:?请指定仓库外的正式签名文件}" --ks-key-alias "${WARDROBE_ALIAS:?请指定签名别名}")
    if [[ -n "${WARDROBE_PASS_FILE:-}" ]]; then opts+=(--ks-pass "file:$WARDROBE_PASS_FILE"); fi ;;
  *) echo '用法：./build.sh [themes|debug|release]' >&2; exit 2 ;;
esac
out="dist/rime-wardrobe-$mode.apk"
apksigner sign "${opts[@]}" --v4-signing-enabled false --out "$out" "$b/aligned.apk"
zipalign -c 4 "$out"
apksigner verify --verbose --print-certs "$out"
aapt dump badging "$out" | sed -n '1p'

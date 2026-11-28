#!/usr/bin/env bash
# Zabalí každý skill do samostatného ZIPu pro nahrání do claude.ai (Customize → Skills → Upload).
# Skilly v pluginu odkazují na sourozence (../yt-script/references/…, ../yt-viral/scripts/…).
# Samostatný ZIP je nevidí, proto sdílené soubory přibalíme do shared/ a cesty přepíšeme.
set -euo pipefail
cd "$(dirname "$0")"
rm -rf dist && mkdir -p dist
SHARED=(skills/yt-script/references/*.md skills/yt-package/references/*.md
        skills/yt-viral/scripts/yt_data.py skills/yt-edit/scripts/strih.py)
for dir in skills/yt-*/; do
  name=$(basename "$dir")
  tmp=$(mktemp -d)
  cp -R "$dir" "$tmp/$name"
  mkdir -p "$tmp/$name/shared"
  cp "${SHARED[@]}" "$tmp/$name/shared/"
  find "$tmp/$name" -name '*.md' -exec sed -i '' -E 's#\.\./yt-[a-z]+/(references|scripts)/#shared/#g' {} +
  (cd "$tmp" && zip -qr "$OLDPWD/dist/$name.zip" "$name")
  rm -rf "$tmp"
  echo "dist/$name.zip"
done
echo "Hotovo: $(ls dist/*.zip | wc -l | tr -d ' ') ZIPů v dist/"

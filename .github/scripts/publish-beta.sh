#!/usr/bin/env bash
# Legt eine Beta-Firmware nach docs/beta/lumi/ und zieht Manifest und
# Flash-Seite nach. Gerufen von beta.yml (jede Beta) und release.yml (der
# Beta-Kanal bekommt nach einem normalen Release denselben Stand, damit
# Beta-Tester nicht auf der letzten Vorabversion stehen bleiben).
#
# Aufruf, im Wurzelverzeichnis des Repos:
#   publish-beta.sh <ordner mit firmware.*.bin> <version ohne v> <release-url>
set -euo pipefail

quelle=$1 version=$2 release_url=$3
ziel=docs/beta/lumi

# Ein normales Release darf eine neuere laufende Beta nicht zurueckdrehen:
# Kommt 0.7.1, waehrend 0.8.0-beta.2 getestet wird, bleibt die Beta stehen.
if [[ $version != *-* && -f $ziel/ota-manifest.json ]]; then
  aktuell=$(jq -r .version "$ziel/ota-manifest.json")
  basis=${aktuell%%-*}
  if [[ $(printf '%s\n' "$version" "$basis" | sort -V | tail -n 1) != "$version" ]]; then
    echo "Beta ${aktuell} ist neuer als ${version}, der Beta-Kanal bleibt unveraendert"
    exit 0
  fi
fi

mkdir -p "$ziel"
cp "$quelle/firmware.factory.bin" "$quelle/firmware.ota.bin" "$ziel/"
md5=$(md5sum "$ziel/firmware.ota.bin" | cut -d' ' -f1)
jq -n --arg version "$version" --arg md5 "$md5" --arg url "$release_url" \
  '{name: "Lumi Beta", version: $version, builds: [{chipFamily: "ESP32-S3",
    ota: {path: "firmware.ota.bin", md5: $md5, release_url: $url}}]}' > "$ziel/ota-manifest.json"
perl -pi -e "s/BETA_VERSION = '[^']*'/BETA_VERSION = 'v${version}'/" docs/index.html
echo "Beta-Kanal steht auf ${version}"

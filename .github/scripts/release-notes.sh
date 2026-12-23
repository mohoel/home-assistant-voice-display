#!/usr/bin/env bash
# Macht aus einem annotierten Tag Titel und Beschreibung des GitHub-Releases:
# erste Zeile der Tag-Nachricht = Titel, der Rest = Beschreibung (Markdown).
# Die Versionsnummer kommt von selbst davor. GitHub haengt darunter seine
# automatische Liste der Pull Requests an.
#
#   git tag -a v0.7.0 --cleanup=verbatim -F notizen.md
#
# Ein einfacher Tag ohne Nachricht geht weiterhin, dann ist der Titel nur die
# Version.
#
# Aufruf: release-notes.sh <tag> <ausgabedatei>
set -euo pipefail

tag=$1 ausgabe=$2
# Der Checkout steht auf main und kennt den Tag nicht.
git fetch --quiet --force origin "refs/tags/${tag}:refs/tags/${tag}"

titel=$tag
: > "$ausgabe"
if [[ $(git cat-file -t "refs/tags/${tag}") == tag ]]; then
  betreff=$(git for-each-ref --format='%(contents:subject)' "refs/tags/${tag}")
  [[ -n $betreff ]] && titel="${tag} – ${betreff}"
  git for-each-ref --format='%(contents:body)' "refs/tags/${tag}" > "$ausgabe"
fi
echo "Titel: ${titel}"
echo "title=${titel}" >> "${GITHUB_OUTPUT:-/dev/null}"

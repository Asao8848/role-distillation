#!/usr/bin/env bash
# diff-anchors.sh — md5sum the 6 anchor images and report drift across versions.
#
# Usage:
#   bash scripts/diff-anchors.sh <character-skill-dir>
#
# Example:
#   bash scripts/diff-anchors.sh \
#       {HERMES_HOME}/skills/identity/example-project-identity
#
# Exit code:
#   0 — anchors present, no drift
#   1 — missing anchors
#   2 — drift detected (same filename, different hash across versions)
set -euo pipefail

SKILL_DIR="${1:?Usage: $0 <character-skill-dir>}"
ANCHORS_DIR="$SKILL_DIR/assets/anchors"

if [[ ! -d "$ANCHORS_DIR" ]]; then
  echo "ERROR: $ANCHORS_DIR not found" >&2
  exit 1
fi

# Find the latest two versions, or all if fewer
mapfile -t VERSIONS < <(find "$ANCHORS_DIR" -mindepth 1 -maxdepth 1 -type d -printf '%f\n' | sort)
VERSION_COUNT=${#VERSIONS[@]}

if [[ $VERSION_COUNT -lt 1 ]]; then
  echo "ERROR: no anchor versions found in $ANCHORS_DIR" >&2
  exit 1
fi

echo "Found $VERSION_COUNT anchor version(s): ${VERSIONS[*]}"

# Standard 6 anchors
STANDARD=(front_full front_45 side_90 back_full face_closeup neck_closeup)

declare -A HASHES_BY_FILE

# Hash all anchors in all versions
for V in "${VERSIONS[@]}"; do
  echo
  echo "=== $V ==="
  for ANCHOR in "${STANDARD[@]}"; do
    FILE="$ANCHORS_DIR/$V/${ANCHOR}.png"
    if [[ -f "$FILE" ]]; then
      HASH=$(md5sum "$FILE" | awk '{print $1}')
      echo "  $ANCHOR.png  $HASH"
      KEY="$ANCHOR"
      HASHES_BY_FILE["$KEY/$V"]="$HASH"
    else
      echo "  $ANCHOR.png  MISSING"
    fi
  done
done

# Drift detection: if 2+ versions exist, compare hashes
if [[ $VERSION_COUNT -ge 2 ]]; then
  LATEST="${VERSIONS[-1]}"
  PREVIOUS="${VERSIONS[-2]}"
  echo
  echo "=== Drift check: $PREVIOUS -> $LATEST ==="
  DRIFT=0
  for ANCHOR in "${STANDARD[@]}"; do
    PREV="${HASHES_BY_FILE[$ANCHOR/$PREVIOUS]:-MISSING}"
    CURR="${HASHES_BY_FILE[$ANCHOR/$LATEST]:-MISSING}"
    if [[ "$PREV" == "MISSING" || "$CURR" == "MISSING" ]]; then
      echo "  $ANCHOR.png  SKIPPED (missing in one version)"
      continue
    fi
    if [[ "$PREV" != "$CURR" ]]; then
      echo "  $ANCHOR.png  DRIFT  $PREV -> $CURR"
      DRIFT=1
    else
      echo "  $ANCHOR.png  same"
    fi
  done
  if [[ $DRIFT -ne 0 ]]; then
    echo
    echo "Drift detected. If baseline / hair / face fields in profile.yaml changed, this is expected."
    echo "If not, re-run the full anchor set with the same base_seed."
    exit 2
  fi
fi

echo
echo "OK: no unexpected anchor drift."

#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MOBILE_DIR="$ROOT_DIR/apps/mobile"

if ! command -v flutter >/dev/null 2>&1; then
  echo "Flutter SDK was not found on PATH. Install Flutter and retry." >&2
  exit 1
fi

cd "$MOBILE_DIR"
flutter create \
  --platforms=android,ios \
  --org com.englishlearning \
  --project-name englishlearning_mobile \
  --no-pub .

#!/usr/bin/env bash
# Install the ProRouter provider config for OpenCode (Linux/macOS).
# Usage: ./scripts/setup.sh [--dry-run] [--config-dir DIR]
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(dirname "$SCRIPT_DIR")"
SOURCE_CONFIG="$REPO_DIR/configs/opencode.json"
DRY_RUN=0
CONFIG_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/opencode"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run) DRY_RUN=1; shift ;;
    --config-dir) CONFIG_DIR="$2"; shift 2 ;;
    -h|--help) grep '^#' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "Unknown option: $1" >&2; exit 2 ;;
  esac
done

TARGET="$CONFIG_DIR/opencode.json"
echo "Source : $SOURCE_CONFIG"
echo "Target : $TARGET"

run() {
  if [[ $DRY_RUN -eq 1 ]]; then echo "DRY-RUN: $*"; else "$@"; fi
}

if [[ -f "$TARGET" ]]; then
  BACKUP="$TARGET.bak-$(date +%Y%m%d%H%M%S)"
  echo "Existing config found; it will be backed up to $BACKUP"
  run cp "$TARGET" "$BACKUP"
fi

run mkdir -p "$CONFIG_DIR"
run cp "$SOURCE_CONFIG" "$TARGET"
echo "Installed ProRouter provider config."
echo
echo "Next steps:"
echo "  1. export PROROUTER_API_KEY=pro_sk_live_your_key   # add to ~/.bashrc or ~/.zshrc"
echo "  2. python3 \"$SCRIPT_DIR/verify_connection.py\" --chat"
echo "  3. opencode   then pick model 'prorouter/deepseek-v4.1-flash'"

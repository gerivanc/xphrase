#!/usr/bin/env bash
# XPhrase Generation launcher - works from any directory: ./xphrase.sh --help
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHONPATH="$DIR/src${PYTHONPATH:+:$PYTHONPATH}" exec python3 "$DIR/src/xphrase/main.py" "$@"

#!/usr/bin/env bash
# Runs the deck kit's self-check; skips when python-pptx is not installed.
python3 -c 'import pptx, PIL' 2>/dev/null || { echo "skip power-point (needs python-pptx and Pillow)"; exit 0; }
exec python3 -B "$(dirname "$0")/scripts/test_kit.py"

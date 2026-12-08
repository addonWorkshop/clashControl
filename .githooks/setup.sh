#!/bin/sh
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "Setting up git hooks..."

git config core.hooksPath .githooks

chmod +x "$SCRIPT_DIR/pre-commit" 2>/dev/null

echo "Git hooks configured!"

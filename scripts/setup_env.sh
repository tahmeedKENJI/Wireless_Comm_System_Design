#!/usr/bin/env bash
# Create (or recreate) the project virtual environment in .venv and install requirements.txt.
# Usage: bash scripts/setup_env.sh [--recreate]
# Works on Linux, macOS, and Git Bash / WSL on Windows.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENV_DIR="$REPO_ROOT/.venv"
MIN_MAJOR=3
MIN_MINOR=10

recreate=0
for arg in "$@"; do
    case "$arg" in
        --recreate) recreate=1 ;;
        -h|--help) sed -n '2,4p' "$0"; exit 0 ;;
        *) echo "Unknown option: $arg" >&2; exit 1 ;;
    esac
done

# Find a Python interpreter
PY=""
for candidate in python3 python py; do
    if command -v "$candidate" >/dev/null 2>&1; then PY="$candidate"; break; fi
done
if [ -z "$PY" ]; then
    echo "Python not found. Install Python ${MIN_MAJOR}.${MIN_MINOR}+ first." >&2
    exit 1
fi

# Check the version
if ! "$PY" -c "import sys; sys.exit(0 if sys.version_info >= ($MIN_MAJOR, $MIN_MINOR) else 1)"; then
    echo "Python ${MIN_MAJOR}.${MIN_MINOR}+ required, found $("$PY" --version 2>&1)." >&2
    exit 1
fi
echo "Using $("$PY" --version 2>&1) ($(command -v "$PY"))"

# Create the environment
if [ -d "$VENV_DIR" ] && [ "$recreate" -eq 1 ]; then
    echo "Removing existing $VENV_DIR"
    rm -rf "$VENV_DIR"
fi
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment in $VENV_DIR"
    "$PY" -m venv "$VENV_DIR"
else
    echo "Reusing existing $VENV_DIR (pass --recreate to rebuild it)"
fi

# The venv's own interpreter: bin/ on Linux and macOS, Scripts/ on Windows (Git Bash)
if [ -x "$VENV_DIR/bin/python" ]; then
    VPY="$VENV_DIR/bin/python"
    ACTIVATE="source .venv/bin/activate"
else
    VPY="$VENV_DIR/Scripts/python.exe"
    ACTIVATE="source .venv/Scripts/activate"
fi

echo "Upgrading pip"
"$VPY" -m pip install --upgrade pip --quiet
echo "Installing requirements.txt"
"$VPY" -m pip install -r "$REPO_ROOT/requirements.txt"

echo
echo "Done. Activate the environment with:"
echo "    $ACTIVATE"

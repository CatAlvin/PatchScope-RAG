#!/usr/bin/env bash
set -euo pipefail

python -m pip install -e ".[dev]"
python -m ruff check .
python -m pytest

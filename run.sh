#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
uv run --frozen python scripts/quality_gate.py --coverage

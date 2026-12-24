#!/usr/bin/env python3
"""Validate hydrated manuscript, references, figures, and their checksums."""
import argparse
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from src.project_validation import validate_project  # noqa: E402

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--bindings-only',
        action='store_true',
        help='check committed source bindings without a local quality receipt '
             'or rendering-environment match',
    )
    args = parser.parse_args()
    try:
        report = validate_project(ROOT, require_local_receipt=not args.bindings_only)
    except (OSError, ValueError) as exc:
        print(f"project validation failed: {exc}", file=sys.stderr)
        sys.exit(1)
    print(json.dumps(report, indent=2))

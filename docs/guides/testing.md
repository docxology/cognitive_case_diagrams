# Testing

CI (`.github/workflows/ci.yml`) runs `uv sync --frozen --extra mcp`, binding validation, `scripts/quality_gate.py --coverage` (lint, types, method and MCP tests), and `uv build --no-sources`.

Run the local test checks with:

```bash
uv run --frozen python scripts/quality_gate.py --coverage
```

Keep tests deterministic, offline, and based on real files or crafted temporary fixtures.

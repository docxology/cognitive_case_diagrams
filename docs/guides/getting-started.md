# Getting started

Cognitive case diagrams: an executable review of case-role graphs, compositional grammar, synthetic uncertainty, and measurement models.

## Install and run local checks

```bash
uv sync --frozen --extra mcp
uv run --frozen python scripts/validate_project.py --bindings-only
```

## Verification

```bash
uv run --frozen python scripts/quality_gate.py --coverage
```

Inspect [../verification.md](../verification.md) for what each check proves and
[../repository-standard.md](../repository-standard.md) for the repository
contract. See [../README.md](../README.md) for the documentation front door.

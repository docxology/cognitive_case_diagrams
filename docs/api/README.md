# Cognitive Case Diagrams interfaces

The distribution is `cognitive_case_diagrams`, and its Python import root is
`src`. The [package initializer](../../src/__init__.py) lists its root
exports and loads them on first access. The [module inventory](../api_reference.md)
maps those names and package-level definitions to their source. For example,
`from src import CaseCategory` uses a root export and
`from src.experiments import run_experiments` uses a subpackage export.

## Scientific packages

Use the [quickstart](../quickstart_tutorial.md) for synthetic inputs. The
[module guides](../modules/README.md), [method contracts](../method_contracts.md),
and [claim ledger](../claim_ledger.md) explain how to interpret the
implementations and distinguish checked examples from research proposals.

| Interface | Where to start |
| --- | --- |
| Case roles and categorical examples | [Case systems](../modules/case_systems.md), [diagrams](../modules/diagrams.md), [enriched categories](../modules/enriched_cat.md), and [finite theory profiles](../modules/topos_theory.md) |
| Numerical inference and measurement examples | [Belief updating](../modules/cognitive.md), [finite score distributions](../modules/daif.md), and [case measurement](../modules/quantum.md) |
| Experiment support | [Typed-record aggregation and synthetic experiment exports](experimental.md) |
| Figures | [Visualization](../modules/visualization.md) for plotting functions, configuration, and their source |

## Installed commands and adapters

The [package metadata](../../pyproject.toml) declares both console scripts.

- [`ccd-mcp`](../../src/integrations/server.py) serves the optional MCP
  integration over stdio. Use `--version` for project identity or
  `--list-tools` for a JSON catalog. The [integration guide](../agent_integrations.md)
  explains the SDK setup, read-only resources, and input contracts. The
  [adapter source index](#adapter-exports) lists the importable pieces.
- [`ccd-evidence-status`](../../src/evidence_status.py) prints a local JSON
  status report. `--project-root` selects a project and defaults to the
  working directory. Exit 0 means all evidence stages validated. Exit 1 means
  evidence is incomplete or the project could not be read. The command
  checks retained inputs and files without generating or publishing artifacts.

### Adapter exports

| Module | Names and responsibility |
| --- | --- |
| [Artifact index](../../src/integrations/artifacts.py) | `ArtifactIndex`, `ArtifactError`, `artifact_uri`, and `default_artifact_root` provide read access to the configured public artifact set. |
| [Experiment resources](../../src/integrations/experiments.py) | `EXPERIMENTS_RELATIVE_PATH`, `EXPERIMENTS_RESOURCE_URI`, `ExperimentsNotGeneratedError`, `experiments_path`, `load_experiments`, and `summarize_variables` locate, validate, and summarize retained synthetic results. |
| [Transport inputs and outputs](../../src/integrations/registry.py) | `CASE_ROLE_NAMES` defines the adapter's role vocabulary. `json_safe` converts supported results to finite JSON-compatible values. |
| [Stdio server](../../src/integrations/server.py) | `create_mcp_server`, `tool_catalog`, and `main` build the server, report its tool catalog, and dispatch the CLI. Accessing these exports requires the optional SDK. |

## Internal artifact workflow

| Stage | Source boundary |
| --- | --- |
| Source-bound quality | [Quality gate](../../scripts/quality_gate.py) runs lint, type checks, and optional test coverage. [Release validation](../../src/release_validation.py) binds test evidence to the source and documentation inputs. |
| Numerical artifacts and figures | [Experiment runner](../../src/experiments/runner.py) produces the synthetic study results. [Diagram generation](../../scripts/generate_diagrams.py) orchestrates plot writers and records the figure registry. |
| Manuscript preparation | [Metrics](../../src/generate_manuscript_metrics.py), [typed variables](../../src/manuscript_variables.py), [injection](../../src/manuscript_injection.py), and [validation](../../src/project_validation.py) produce and verify hydrated chapters under `output/manuscript/`. |
| Publication evidence | [Web correction](../../src/web_correction.py), [visual review evidence](../../src/publication_review.py), [metadata](../../src/release_metadata.py), and [release bundling](../../src/release_bundle.py) support the documented checks. |

Follow the [pinned reproduction guide](../reproduction.md) for regeneration
and manuscript rendering and the [release workflow](../release_workflow.md)
for publication evidence and review.

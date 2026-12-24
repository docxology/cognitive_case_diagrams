# Synthetic experiment and aggregation imports

Use the [claim ledger](../claim_ledger.md) and
[experiment package guide](../../src/experiments/README.md) for methods,
uncertainty conventions, and interpretation. The experiments generate seeded
synthetic data.

## Experiment package

The [initializer](../../src/experiments/__init__.py) exposes these names.

| Module | Exports and contract |
| --- | --- |
| [Runner](../../src/experiments/runner.py) | `run_experiments` accepts a typed config, a configuration dictionary, or defaults, and returns JSON-compatible results. `validate_experiment_results` checks the schema, finiteness, source binding, and sanity controls before consumers use the result. `RESULTS_SCHEMA_VERSION` identifies the result schema, `DEFAULT_RESULTS_PATH` identifies the normal artifact path, and `assert_finite_json` checks values before serialization. |
| [Configuration](../../src/experiments/config.py) | `ExperimentConfig` combines `AggregationConfig`, `CalibrationConfig`, `FilteringConfig`, `ProjectionConfig`, `QuantileConfig`, `SanityConfig`, and `SensitivityConfig`. `DEFAULT_CONFIG` supplies defaults and `ConfigError` names invalid configuration. `estimated_work_units` reports the aggregate work proxy enforced by `validate` alongside the per-field caps. `load_config` and `save_config` handle JSON files, while `canonical_config_json` and `config_sha256` bind the configuration to a stable digest. |
| [Serialization](../../src/experiments/serialization.py) | `results_to_json` serializes the result and `write_results` writes it to disk. |
| [Random streams](../../src/experiments/rng.py) | `STREAM_IDS`, `master_rng`, and `replicate_rng` name the reserved study streams, create a seed-based master generator, and create reproducible per-study replicate generators. |
| [Statistics](../../src/experiments/stats.py) | `Z95` and `normal_z` supply critical values, `mean_ci` and `paired_mean_ci` return a mean and interval, `wilson_score_interval` handles binomial proportions, and `ci_block` builds the structured interval record. |

## Aggregation package

The [initializer](../../src/aggregation/__init__.py) exposes a small set of
post-extraction operations over typed records. The public examples use
synthetic records and require the caller to supply typed inputs.

| Module | Exports and contract |
| --- | --- |
| [Record adapter](../../src/aggregation/adapter.py) | `load_claim_records` reads records from a file and `to_canonical_dict` validates and projects a record to the canonical fields. |
| [Localization](../../src/aggregation/localize.py) | `canonical_key` and `localize` derive keys and group records. `without_regime` returns copies of the records with the regime field set to `None`. |
| [Diagnostics](../../src/aggregation/diagnostics.py) | `normalized_tokens` and `token_jaccard` compare text representations. `class_paraphrase_inflation`, `corpus_paraphrase_inflation`, `compatibility_graph`, `triangle_closure`, `regime_conflicts`, and `regime_conflicts_projected` summarize the supplied records and their relationships. |
| [Synthetic inputs](../../src/aggregation/synthetic.py) | `generate_claim_corpus` and `generate_claim_corpus_seeded` create typed example records for the diagnostic lane. |

Return to the [main interface guide](README.md) for Python, command-line, and
adapter integration.

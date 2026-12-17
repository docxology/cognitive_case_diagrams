# Documentation

Start with [project README](../README.md), [method contracts](method_contracts.md), and the [claim ledger](claim_ledger.md). Version and publication identity come from canonical configuration and generated citation metadata; all implemented numerical studies use synthetic inputs.

- [Quickstart](quickstart_tutorial.md) for installation and synthetic examples.
- [Reproduction guide](reproduction.md) for the local build and pinned PDF, HTML, and EPUB validation.
- [Architecture](architecture_overview.md): actual source-to-artifact flow.
- [Interface guide](api/README.md), [source index](api_reference.md), and
  [module guides](modules/README.md): Python, commands, and integration.
- [Theory map](theory_implementation_map.md): what each package does and does not establish.
- [Glossary](glossary.md) and [literature guide](literature_guide.md): terminology and primary-source provenance.
- [Figure index](manuscript_figure_index.md): all manuscript image references.
- [Extension guide](extension_guide.md): adding real contracts and evidence.
- [Manuscript](manuscript/README.md): numbered source chapters and metadata.
- [Comprehensive review](comprehensive_review.md): changes, checks, and remaining limits.
- [Release workflow](release_workflow.md): evidence contracts, rebuild order, artifact integrity, and publication boundaries.
- [Backlog](backlog.md) and [manuscript status](manuscript-status.md).
- [Agent integration](agent_integrations.md): optional MCP access and installable workflow skill.

Figure accessibility descriptions are authored in [figure_alt_text.json](figure_alt_text.json); the generator copies them into the checksummed registry, and the artifact gate rejects missing or stale descriptions.

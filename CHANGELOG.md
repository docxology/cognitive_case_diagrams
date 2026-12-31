# Changelog

All notable changes to `cognitive_case_diagrams` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Adopted the docxology public-repository standard with guides, an API index,
  a verification record, a compliance profile, and manuscript metadata.
- Added this changelog using the release version in the package, citation,
  and manuscript metadata.

### Fixed

- Corrected the date and scope of the [2.7.0 release notes](docs/releases/v2.7.0.md).
- Made chapter image links work in the source and generated manuscript.
  The validator checks both locations against the same registry and rejects
  absolute paths, extra traversal and symlinks.

## [2.7.0] - 2026-09-15

### Added

- Added [claim aggregation and localization](src/aggregation/) with synthetic
  examples and diagnostics for paraphrase inflation, regime conflicts, and
  triangle closure.

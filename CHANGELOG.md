# Changelog

TestSeal follows [Semantic Versioning](https://semver.org/). This file records
changes that affect users; routine dependency and repository-maintenance work
is omitted unless it changes installation or runtime behavior.

## [Unreleased]

### Fixed

- Handle empty files and mode-only Git changes when paths contain spaces.
- Detect changes to any positional `pytest.mark.skipif` condition and recognize
  always-true literal comparisons in assertions and exception handlers.
- Keep unrelated calls separate when comparing tolerances. Report each widened
  parameter when a single call relaxes more than one limit.
- Report snapshot deletions and omit blank evidence so the GitHub Action can
  read reports for snapshots that start with an empty line.
- Run the pre-commit hook through its isolated Python interpreter on systems
  that block generated console launchers.

## [1.0.1] - 2026-09-05

### Fixed

- Detect weakening inside multiline assertions, skip conditions, exception
  handlers, tolerances, and mock calls when their opening line is unchanged.
- Preserve large integer tolerances, apply inverse `assertNotAlmostEqual`
  comparisons correctly, and reject vacuous exception-handler validation.
- Report AST recursion limits as incomplete analysis, fail on misplaced
  standalone policy keys, and filter excluded files before source decoding.
- Encode special filenames in SARIF and return operational errors for broken
  input/output streams.
- Reject malformed trailing diff hunks and surplus change lines; preserve Git
  renames with spaces in their filenames.
- Include the release-check helper required by source-distribution tests.
- Allow empty optional website URL settings to fall back to a configured host,
  and verify production reports against the configured canonical origin.
- Update Next.js and its companion tooling to 16.3.3, and refresh the Action
  test tooling, React types, and documentation dependencies.
- Authenticate public pull-request coverage uploads through Codecov's tokenless
  PR namespace while retaining coverage thresholds and upload failure checks.

### Security

- Isolate Action Python imports and installer subprocesses from checkout-local
  modules and Python environment overrides. Preinstalled packages must be in the
  selected interpreter or virtual environment; user-site and `PYTHONPATH`
  installations are no longer used by the Action.
- Resolve Git and Action interpreter executables through `PATH` rather than
  implicit Windows current-directory lookup. Disable Git text-conversion drivers
  and override display settings and binary attributes for analyzer input.

### Compatibility

- Tolerance findings preserve exact integer values; fingerprints involving large
  integer tolerances may change. Review updated findings before suppressing them.

## [1.0.0] - 2026-08-22

### Added

- `testseal demo`, an offline and configuration-independent installation check
  that runs the real analyzer against a bundled assertion-weakening diff.
- The MkDocs Material documentation site for installation, adoption,
  integrations, configuration, report schemas, security, and troubleshooting.

### Changed

- The documented CLI, configuration, package-root Python API, rule IDs, and
  versioned JSON report are now the supported 1.x compatibility surface.
- CLI report files are replaced atomically, malformed or incomplete unified
  diffs fail clearly, and direct `Config` construction validates resolved
  values.
- The GitHub Action derives pull-request and merge-queue revisions, accepts
  only valid schema-version 1 reports, and leaves summary outputs unset on
  report errors.

### Fixed

- Git diff parsing now handles added and deleted binary files without reading
  nonexistent blobs and honors an explicit worktree `--head` baseline.
- Production website builds now publish the canonical URL and release version.

### Security

- Action reports reject unsafe annotation paths, invalid fingerprints, and
  inconsistent summary counts before any finding output is emitted.
- Release validation covers Python, Action, website, citation, and changelog
  versions; publication is confirmed on PyPI before the GitHub release is
  created.

## [0.1.0] - 2026-08-16

### Added

- Deterministic analysis of Python and pytest diffs through rules `TS001` to
  `TS008`, covering removed or weakened assertions, disabled tests, widened
  tolerances, swallowed exceptions, snapshot updates, suspicious mocks, and
  coupled source/test changes.
- Working-tree, staged, explicit-ref, merge-base, and unified-diff scan modes.
- Text, versioned JSON, and SARIF 2.1.0 reports with stable finding
  fingerprints and reviewed-finding suppression.
- Strict TOML policy, per-rule severity overrides, path filters, and opt-in
  failure thresholds.
- A self-installing pre-commit hook and a bundled Node 24 GitHub Action.
- CI for Python 3.11 through 3.14 on Linux and Python 3.12 on Windows and macOS,
  package verification, and a Vercel-hosted project site.

### Security

- Analysis reads Git data and parses source without importing or executing the
  repository under review.
- The Action invokes Python without a shell and installs only the source
  bundled in the selected TestSeal revision.
- Release automation validates package metadata and publishes artifact
  checksums.

[Unreleased]: https://github.com/satwiksps/testseal/compare/v1.0.1...HEAD
[1.0.1]: https://github.com/satwiksps/testseal/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/satwiksps/testseal/compare/v0.1.0...v1.0.0
[0.1.0]: https://github.com/satwiksps/testseal/releases/tag/v0.1.0

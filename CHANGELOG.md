# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- `--stdio`. Many language clients always pass it, vscode-languageclient
  among them, and the server ended with "unrecognized arguments". It
  names what the server does anyway: speak LSP over stdio.
- The wheel and the source archive carry the manual page: `pip install` puts
  `camt053-lsp(1)` into `share/man/man1` below the prefix. `make wheel-man`
  stages the page in the data folder of the wheel format, `pyproject.toml`
  includes it, and `make wheel-check`, run in CI and before a release, fails
  when a wheel has no page.
- A manual page, `camt053-lsp(1)`. `make man` generates it from the
  parser of the command line, with `scripts/gen_cli_docs.py`; what the
  parser does not know (exit status, examples) is in
  `scripts/man_pages.py`. A test compares the page with `--help`, in both
  directions.
- `GNUmakefile`: `make install` and `make uninstall` with `PREFIX` and
  `DESTDIR` for the launcher and its page, as in pain001. `make man-check`,
  run in CI, installs into an empty folder and fails when a program has
  no page or `man` gives a warning.

### Changed

- With GNU make, `make install` is now the Unix install. For the Python
  dependencies, use `make dev` or `poetry install`.
- The parser of the command line moves from `server.main` to
  `camt053_lsp/_cli.py`; the options are the same.
- Dependency updates folded from Dependabot (#156, #157): ruff 0.17.8;
  filelock 4.7.0, urllib3 2.8.1, virtualenv 21.19.0 and poetry 2.5.4 in
  the audit and build trees; and the newest digest for the ClusterFuzzLite
  base image. `poetry.lock` no longer holds Poetry itself and what it
  needs: nothing in `pyproject.toml` asks for them.
- The shared suite conformance file is split by theme into
  `tests/test_suite_conformance.py` (versioning, the coverage gate, the
  Python floor) and `tests/test_suite_conformance_tooling.py` (shipped
  files, toolchain, CI), each within the 500-line file ceiling and each
  with its own canonical stamp. Every assertion is unchanged;
  `_dev_spec` is split into helpers to bring it under the complexity
  ceilings, and a new check fails if either file goes missing.
- The copy also catches up with the canonical one: the release-workflow
  check accepts a published GitHub release as well as a tag push.
- Dependency updates folded from Dependabot (#128, #131, #137): ruff
  0.17.6, packaging 26.4 and complexipy 9.0.0; certifi 2026.11.20 and
  virtualenv 21.16.0 (both floored in `requirements/build.in`) and
  poetry 2.5.2 in the build tree; and a new digest for the
  ClusterFuzzLite base image. complexipy 9 scores cognitive complexity
  differently, so `compare()` in `scripts/check_complexity.py` is split
  in two to stay within the ceiling, and the baseline drops
  `code_actions`, now within it.

### Security

- `requirements/audit.in` and `build.in` floor `filelock >= 4.3.0` and
  their locks carry 4.3.3 (they pinned 4.2.9), so none of the 30
  filelock advisories published on 2026-12-04 (GHSA-jcf5-mpj4-xfg8 and
  29 others, all fixed in 4.3.0) can resolve. Only filelock moved.

## [0.0.26] - 2026-11-09

The camt053 suite's 0.0.26 release, core first. What the server
returns for a document is unchanged. camt053 0.0.26 moves its REST
stack into a `camt053[api]` extra; this server never imports
`camt053.api`, so it keeps depending on plain `camt053`.

### Changed

- No longer declares `anyio`, which it never imports: camt053 0.0.25
  already floors it at 4.14.2, and from camt053 0.0.26 nothing in this
  server's tree needs it.
- `poetry.lock` drops 21 packages nothing depends on (cyclonedx-bom
  and its tree), which an earlier Dependabot fold had left in it.
- Development tools from the python-dependencies group (#119), and a
  stable `<job> (all)` required check after each versioned test matrix
  (#118).

## [0.0.25] - 2026-10-29

The camt053 suite's 0.0.25 release, core first. The suite moves
together because camt053-mcp takes a development-tool update
(Dependabot #147: pytest-asyncio 1.4.1, complexipy); what the
server returns for a document is unchanged.

### Changed

- Requires `camt053 >= 0.0.25, < 1` in `pyproject.toml` and
  `requirements/{fuzz,lint,test}.in`, and the hash-pinned
  requirement files pin the published camt053 0.0.25.

## [0.0.24] - 2026-10-29

The camt053 suite's 0.0.24 release, core first. Every member drops
Python 3.10 and requires the 0.0.24 core. What the server returns for a
document is unchanged.

### Removed

- **Python 3.10 is no longer supported; the floor is 3.11.** This is a
  decision for the whole camt053 suite: 3.10 reaches end of life in
  October 2026, and current Hypothesis releases need 3.11. The CI matrix
  is 3.11 to 3.14, ruff, black and mypy target 3.11, the `tomli`
  backport and the 3.10 `tomllib` fallback in
  `scripts/check_suite_consistency.py` are gone, and `poetry.lock` and
  every hash-pinned `requirements/*.txt` are resolved for 3.11. On 3.10,
  pip keeps resolving 0.0.23.

### Security

- `msgpack >= 1.2.3` (GHSA-j586-36cw-2gc2, CVE-2026-114613, high) in
  `requirements/build.in` and `audit.in`, where it arrives through
  cachecontrol: the C extension leaks a rejected map value and its
  streaming `Unpacker` can drop a stale reference. `build.txt` pinned
  1.2.1. The advisory was published after camt053-lsp 0.0.23 and has
  no Dependabot alert here, so `pip-audit` found it.
- `requirements/build.txt` floors `filelock >= 4.2.1` (GHSA-9vhv-jxww-xfm5,
  GHSA-567q-5qvw-pf92, GHSA-v4x8-3wr5-3wq8; it pinned 3.32.3) and
  `virtualenv >= 21.14.13` (GHSA-cx6f-vjhg-g3cc; it pinned 21.14.11), and
  `requirements/audit.txt` floors `filelock >= 4.2.1` (it pinned 4.1.0 on
  Python 3.10). filelock 4.2.1 needs Python 3.11, and only Python 3.12
  jobs install these two trees, so `make pip-compile` compiles them for
  3.12 and every other tree for the 3.11 floor.

### Changed

- `requirements/lint.in` pins ruff 0.17.2.

## [0.0.23] - 2026-10-20

The camt053 suite's 0.0.23 release, core first. For this server: JSONC
stripping in linear time, the camt053 0.0.23 floor, three advisory floors,
and the complexity, version and dependency-audit gates the rest of the
family carries.

### Fixed

- **JSONC stripping was quadratic.** Each comma copied the rest of the
  document to look for a closing bracket, so a 1.2 MB file took 3.2 s on
  every change (4 MB took 34 s). Both passes are now linear and live in
  `camt053_lsp/_jsonc.py`; output is unchanged on eleven pinned edge cases
  and 200,000 random inputs. `tests/test_stress.py` holds the scaling.
- **anyio 4.14.2 or newer** is required: earlier releases are affected by
  GHSA-3w57-8xmc-8v26, GHSA-5p39-cfhj-2xmp and GHSA-82r6-8w77-94w6, and
  `poetry.lock` resolved 4.14.0.
- The hash-pinned build tooling floors **urllib3 at 2.8.0** and
  **virtualenv at 21.7.13** (GHSA-gh4c-6fx4-qh6g, GHSA-8988-9cw3-xx77,
  GHSA-vxq7-64xx-v4gw; GHSA-94p9-xgh2-xp45, GHSA-9h9j-4vrj-gf7g,
  GHSA-x78j-v8h9-3j2q, GHSA-p58f-9548-mpm2).
- **certifi 2026.10.19** everywhere it resolves (GHSA-6q48-6c7w-9gw2,
  compromised emSign ECC Root CA - G3 intermediates): floored in the
  build tooling, and through `camt053` 0.0.23 in the lock and the test,
  fuzz and lint requirements.
- `scripts/check_suite_consistency.py` compares this tree with
  camt053-lsp's own release (the shared copy, with `THIS`), so the window
  between the core's tag and this one no longer reports a false mismatch.
- `scripts/suite-status.sh` now includes `camt053-loader-mt942`.
- The GitHub release is created as `camt053-lsp X.Y.Z`, not `vX.Y.Z`.
- The last tag-referenced actions and the unpinned `pip install poetry`
  are pinned (Scorecard Pinned-Dependencies).

### Added

- A **complexity gate**: `scripts/check_complexity.py` holds every function
  to cyclomatic 10, cognitive 15, Halstead difficulty 30 and 60 lines (500
  per file) against `complexity-baseline.json`, which may only shrink. It
  starts at four offenders, all in `camt053_lsp/server.py`.
- `scripts/verify_versions.py` and a "Version sources agree" workflow:
  `pyproject.toml`, `__version__`, this file, `CITATION.cff`, the README
  callout, `SECURITY.md` and the camt053 floor must name one version.
- A blocking **Dependency Audit** CI job: `pip-audit` over the locked
  Poetry environment and every `requirements/*.txt`.
- `CITATION.cff`, `AGENTS.md`, `docs/POLICIES.md`, `docs/BENCHMARKS.md`,
  `docs/COMPARISON.md`, and a VHS demo (`make demo`).

### Changed

- Requires **camt053 0.0.23** or newer (was 0.0.17), the core release of
  the same suite version; the hash-pinned requirements had drifted to
  0.0.15. `scripts/verify_versions.py` fails when the floor in
  `pyproject.toml` or `requirements/*.in` differs from this version.
- Folded Dependabot updates: black 26.10.1, ruff 0.17.1, mypy 2.4.0,
  poetry 2.5.1, cyclonedx-bom 7.5.0, the github-actions group (checkout
  and setup-python 7, codeql-action 4.38.3, scorecard-action 2.5.0) and
  the oss-fuzz base image.
- The README follows the portfolio template; `SECURITY.md`,
  `docs/RELEASING.md` and the PR template are corrected against the live
  settings and the release process.

### Removed

- `scripts/suite-release.sh`, which made bare version-bump releases,
  merged them itself and tagged without the project name.

## [0.0.20] - 2026-08-29

Aligns the `camt053` suite on one version number, and adds the scheduled
drift check this repository was missing.

### Added

- `scripts/check_suite_consistency.py` and a scheduled `Suite
  Consistency` workflow compare this tree, and every published member of
  the suite, against PyPI. A member left a release behind still installs
  and still passes its own tests; only the index disagrees, and only if
  somebody looks.

### Changed

- Version aligned to `0.0.20` across all six `camt053` packages, which
  had drifted to `0.0.18`, `0.0.18`, `0.0.19`, `0.0.18`, `0.0.16` and
  `0.0.16`.
- Refreshed the vendored `tests/test_suite_conformance.py` to the
  current canonical copy.

## [0.0.18] - 2026-08-29

Brings this repository onto the **suite conformance gate**.

### Added

- **`benches/bench_diagnostics.py`** — how long the editor waits.

  A language server is not measured in throughput. It is measured against
  a person typing: the client recomputes diagnostics on every change, so
  the only question is whether the answer arrives before the user
  notices. The table marks two thresholds — **16 ms** (one frame, feels
  instantaneous) and **100 ms** (the limit of "reacting instantly").

  The number to read is the **budget**: how large a document stays
  interactive. It is a budget, not a score.

  For comparison across the three language servers in the suite, all
  doing the same shape of work:

  | Server | Cost | Interactive budget |
  |---|---|---|
  | `bankstatementparser-lsp` | 0.0018 ms/entry | ~56,000 entries |
  | `pain001-lsp` | 0.08 ms/record | ~1,200 records |
  | `camt053-lsp` | **0.86 ms/record** | **~116 records** |

  The malformed column matters too: that is the state a document spends
  most of its life in while somebody is typing. A linter fast on valid
  input and slow on invalid input is slowest exactly when the editor
  calls it most.

  Nothing asserts a timing threshold — wall-clock is not comparable
  between machines, and a flaky performance gate teaches people to
  ignore red. CI runs `--quick`, so a benchmark that stops compiling
  fails the build rather than rotting.

  **This server is the outlier, and the benchmark exists to say so.** At
  0.86 ms per record it leaves the "instant" band at roughly 116 records
  and takes over half a second per keystroke on a 500-record document —
  an editor that feels broken. `pain001-lsp` does the same shape of work
  at **0.08 ms per record**, about ten times cheaper, which says the cost
  is specific to this server rather than inherent to the task.

  Nothing is changed here to address it: that is a performance fix with
  its own risks, and it deserves its own change rather than being
  smuggled into a release that adds a benchmark. The number is now
  measured, published and watched.

- **`tests/test_suite_conformance.py`** — invariants shared by every
  repository in the suite, vendored from one canonical copy and
  checksummed by its own test.

### Changed

- CI lints, formats and runs `benches/` alongside everything else.
- `tests/test_suite_conformance.py` is excluded from black: it is
  generated, and the suite uses three different line lengths.

## [0.0.17] - 2026-08-28

Suite release with `camt053` 0.0.17, which moves to **xmlschema 4**. No
functional change in this package.

### Changed

- **The `camt053` floor moves to `>=0.0.17`.** 0.0.17 is the first
  release built against `xmlschema >=4.3.2`. A resolver left free to
  pick 0.0.16 would install xmlschema 3 alongside packages that now
  need 4, and the conflict surfaces at import rather than at install.

## [0.0.16] - 2026-08-21

Suite release with `camt053` 0.0.16. No functional change in this
package.

### Changed

- **Version aligned to the suite.** Every package in the `camt053`
  suite now ships the same number, so there is no compatibility table to
  consult. See `camt053.suite`, which a daily job checks against PyPI.

- **The `camt053` floor moves to `>=0.0.16`,** from `>=0.0.6`. That
  floor had not been revisited in nine releases — it still resolved, so
  nothing ever complained about it.

## [0.0.14] - 2026-07-16

### Changed

- **Version** — suite-wide lockstep bump to `0.0.14`, keeping the ISO
  20022 camt053 suite packages on the same version as the core
  `camt053` 0.0.14 release.
- **Dependencies** — `camt053` 0.0.13 → 0.0.14 in `poetry.lock` and the
  hash-pinned `requirements/{fuzz,lint,test}.txt` CI pins (camt053
  only; no other pins move).

### Security

- **click 8.1.7 → 8.4.2** (PYSEC-2026-2132 / CVE-2026-7246) — bumped the
  transitive `click` pin past the vulnerable range (fixed in >=8.3.3) by
  updating `camt053` 0.0.9 → 0.0.13 in `poetry.lock` and regenerating the
  hash-pinned `requirements/{fuzz,lint,test}.txt` (also picks up
  `markupsafe` 2.1.5 → 3.0.3 as a transitive update). Resolves OpenSSF
  Scorecard Vulnerabilities alert #57.

## [0.0.13] - 2026-07-16

### Added

- **Load/stress test suite** (`tests/test_stress.py`) that hammers the
  server's hot paths — document open/change diagnostics, completion, and
  hover — with sustained concurrent requests (8 workers x 400 iterations
  per path), asserting zero errors, bounded p95 latency, and bounded
  memory growth (`tracemalloc`). Marked `perf` and excluded from the
  default gate; run with `pytest -m perf --no-cov`.

### Changed

- **Version** — suite-wide lockstep alignment to `0.0.13` (versions
  `0.0.10`–`0.0.12` were skipped in this repo to realign with the rest of
  the camt053 suite).
- **Server version string** — the version announced to LSP clients now
  derives from `__version__` instead of a stale hardcoded `"v0.0.5"`.
- **Dependencies** — folded all open Dependabot bumps: `camt053`
  0.0.6 → 0.0.9, `ruff` 0.15.20 → 0.15.21 and `mypy` allowed up to `<3.0`
  in the lint pins, `github/codeql-action` and
  `actions/attest-build-provenance` SHA bumps, and the ClusterFuzzLite
  `base-builder-python` image digest refresh.

## [0.0.9] - 2026-06-27

### Added

- **`--log-level` CLI flag** (`{DEBUG,INFO,WARNING,ERROR}`, default
  `WARNING`) that configures Python `logging` before the server starts.
  Logs are written to stderr so they never corrupt the LSP stdio
  transport; `basicConfig(force=True)` ensures the level applies even when
  a dependency has already configured the root logger.
  ([#45](https://github.com/sebastienrousseau/camt053-lsp/issues/45)).
- **Cross-repo release tooling** for the lockstep-versioned suite:
  `scripts/suite-status.sh` (read-only drift check across local / tag /
  GitHub Release / PyPI) and `scripts/suite-release.sh` (safe-by-default,
  idempotent orchestrator that bumps, PRs, merges, tags, and releases every
  package). A weekly `suite-version-check.yml` workflow guards against drift.
  See [`docs/RELEASING.md`](docs/RELEASING.md).

### Changed

- **Version** — suite-wide lockstep bump to `0.0.9`.

### Security

- **Keyless-signed releases** — the release workflow now signs every
  distribution with sigstore/cosign (Fulcio + Rekor via the workflow's OIDC
  identity) and attaches the `.sig` + `.pem` to the GitHub release, on top of
  the existing SLSA build-provenance attestations (OpenSSF Scorecard
  `Signed-Releases`).

## [0.0.8] - 2026-06-26

### Changed

- **Version** — suite-wide lockstep bump to `0.0.8`. No functional changes.

## [0.0.7] - 2026-06-26

### Added

- **CLI `--version` / `--help` flags** — `camt053-lsp --version` prints the
  package version and `--help` prints usage; running with no arguments serves
  LSP over stdio as before
  ([#37](https://github.com/sebastienrousseau/camt053-lsp/issues/37)).
- **Editor setup examples** — dedicated Helix (`languages.toml`) and
  Emacs/Eglot (`init.el`) configuration sections in the Quickstart
  ([#38](https://github.com/sebastienrousseau/camt053-lsp/issues/38),
  [#39](https://github.com/sebastienrousseau/camt053-lsp/issues/39)).
- **More `_looks_like_xml` edge-case tests** — UTF-8 BOM and empty/blank
  input ([#40](https://github.com/sebastienrousseau/camt053-lsp/issues/40)).

### Security

Supply-chain and CI hardening to raise the OpenSSF Scorecard rating and clear
the imported Scorecard code-scanning alerts.

- **Pinned all GitHub Actions to full commit SHAs** (with version comments) in
  every workflow, replacing mutable tag/branch references
  (`Pinned-Dependencies`).
- **Hash-pinned every CI/release pip install** via new
  `requirements/*.txt` files compiled with `uv pip compile --generate-hashes`
  and installed with `pip install --require-hashes`. The test job now imports
  the package through `python -m pytest` (repo root on `sys.path`) instead of
  an un-pinnable `pip install -e .`. Regenerate with `make pip-compile`.
- **Applied least-privilege `GITHUB_TOKEN` permissions** in `release.yml`:
  the top-level token is now read-only, with `contents: write` (and
  `id-token`/`attestations: write`) granted only on the jobs that need them
  (`Token-Permissions`).
- **Added fuzzing** — an Atheris harness (`fuzz/fuzz_parser.py`) exercising the
  total document-processing entry points, wired into ClusterFuzzLite
  (`.clusterfuzzlite/`) with PR and scheduled batch workflows (`Fuzzing`).
- **Hardened checkouts** with `persist-credentials: false` across workflows.

### Documentation

Work toward the OpenSSF Best Practices **gold** badge.

- **Per-file copyright + `SPDX-License-Identifier: Apache-2.0` headers** added
  to every source file (`copyright_per_file` / `license_per_file`).
- **Documented code-review, test-coverage, and reproducible-build standards**
  in `CONTRIBUTING.md` (`code_review_standards` and supporting criteria).
- **Made the OpenSSF Best Practices badge consistent** with the other badges
  (shields.io `for-the-badge` style).

## [0.0.6] - 2026-06-22

### Added

- **In-editor CBPR+ Nov 2026 diagnostics for camt.05x XML documents**.
  When the LSP opens or receives changes for an XML file (detected by
  content sniff: leading `<?xml` or bare root element, tolerant of
  whitespace), it runs
  `camt053.services.check_cbpr_readiness` and publishes one
  diagnostic per issue: error-severity for unstructured-only postal
  addresses (the Nov 2026 reject case) and unknown schemas;
  warning-severity for deprecated schema versions. The XPath-style
  location of each `<PstlAdr>` is included in the diagnostic message;
  precise line/column mapping (via `lxml.sourceline`) is tracked as a
  v0.0.7 enhancement. JSON reversing-entry documents continue to use
  the existing record-validation path; the LSP dispatches on document
  content, so editors do not need new file-type registration.

Part of the v0.0.6 batch tracked in #16.

## [0.0.5] - 2026-06-19

### Fixed

- **Broken documentation links** — the `https://camt053.com` URLs in the README
  and the `homepage` field in `pyproject.toml` pointed at a domain that no
  longer resolves. They now point at the published documentation site at
  <https://sebastienrousseau.github.io/camt053/>
  ([#4](https://github.com/sebastienrousseau/camt053-lsp/issues/4)).

### Changed

- **Version** — bumped to `0.0.5` as part of the suite-wide lockstep version
  bump across the `camt053` projects. There are no functional changes to the
  Language Server in this release beyond the documentation link fix.

## [0.0.4] - 2026-06-19

### Added

- **Security policy** — a `SECURITY.md` describing supported versions, private
  vulnerability reporting via GitHub Security Advisories, response timelines,
  and scope for the Language Server
- **Dependabot** — weekly dependency update configuration for the `pip` and
  `github-actions` ecosystems, grouped and labelled for easier review
- **CodeQL** — a weekly (and push / pull-request) CodeQL scanning workflow
  running the `security-and-quality` query suite for Python
- **Bandit** — a `Security Scan` CI job that runs Bandit (`-ll`) over
  `camt053_lsp/` to catch medium- and high-severity issues
- **Issue & PR templates** — GitHub bug-report and feature-request issue
  templates (with a security-advisory contact link) and a pull-request template
- **CODEOWNERS** — a `CODEOWNERS` file requesting review from the maintainer on
  all changes

## [0.0.3] - 2026-06-19

### Fixed

- **Version consistency** — `camt053_lsp.__version__` and the version announced
  by the `LanguageServer` to clients now match the packaged `pyproject.toml`
  version. Previously `__version__` was `0.0.1` and the server announced
  `v0.0.2` while the published package was `0.0.2`, so the reported versions
  drifted from the actual release. A new version-consistency test asserts that
  `__version__` equals the `pyproject.toml` `version`, guarding against
  recurrence.

## [0.0.2] - 2026-06-18

### Added

- **Code actions** — a `code_actions` helper and a `textDocument/codeAction`
  handler that, for each record missing required fields (from
  `services.get_required_fields`), propose a quick-fix that inserts the missing
  keys (with empty placeholder values) into that record. Valid records and
  malformed JSON propose no action
- **Message-type hover** — hovering a supported `camt.05x` message-type token
  now shows its human-readable name (e.g.
  `camt.053.001.14 — Bank To Customer Statement`) via the new `hover_markup` /
  `message_type_name` helpers; field-description hover is unchanged
- **Document symbols (outline)** — a `document_symbols` helper and a
  `textDocument/documentSymbol` handler that produce one symbol per record
  (named `Record N`, with `statement_msg_id` / `entry_ref` as detail) and a
  child symbol per field, each with a best-effort line number. Malformed JSON
  yields an empty outline
- **Formatting** — a `format_text` helper and a `textDocument/formatting`
  handler that pretty-print the document with a stable 2-space indent while
  preserving key order, returned as a single full-document `TextEdit`. Invalid
  JSON leaves the document unchanged
- **JSONC tolerance** — a dependency-free pre-step strips `//` line comments and
  trailing commas before parsing, so diagnostics, symbols, and formatting all
  work on JSONC data files. Clean JSON behaviour is unchanged

### Deferred

- YAML data-file support is noted as a future enhancement and is not yet
  implemented (no YAML dependency added in this release)

## [0.0.1] - 2026-06-16

### Added

- Initial release of `camt053-lsp`, a [pygls](https://github.com/openlawlibrary/pygls)-based
  Language Server Protocol (LSP) server for authoring camt053 reversing-entry
  data JSON files (Python 3.10+)
- A `camt053-lsp` console entry point that starts the language server over
  stdio for editor LSP clients
- **Diagnostics** — schema validation of each record against a message
  type's input JSON Schema (missing required fields, types, patterns) plus
  IBAN / BIC validation of identifier fields
- **Completion** — every input field (with its schema description) and the
  full list of supported camt message types
- **Hover** — schema descriptions for the field under the cursor
- Pure, importable helper functions (`compute_diagnostics`,
  `completion_items`, `hover_text`) backed by the shared `camt053.services`
  layer, so editor behaviour matches the CLI, REST API, and MCP server
- Part of the **camt053 suite** alongside the core `camt053` library and the
  `camt053-mcp` Model Context Protocol server

[0.0.26]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.26
[0.0.25]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.25
[0.0.24]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.24
[0.0.23]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.23
[0.0.20]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.20
[0.0.18]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.18
[0.0.17]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.17
[0.0.16]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.16
[0.0.14]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.14
[0.0.13]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.13
[0.0.9]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.9
[0.0.8]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.8
[0.0.5]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.5
[0.0.4]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.4
[0.0.3]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.3
[0.0.2]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.2
[0.0.1]: https://github.com/sebastienrousseau/camt053-lsp/releases/tag/v0.0.1

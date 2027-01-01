# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.40.1+openai.2.3.0.20270101](https://github.com/genai-rs/openai-client-base/compare/v0.40.0+openai.2.3.0.20261229...v0.40.1+openai.2.3.0.20270101) - 2027-01-01

### Added

- update generated client from latest OpenAPI spec

### Other

- *(deps)* Lock file maintenance

## [0.40.0+openai.2.3.0.20261229](https://github.com/genai-rs/openai-client-base/compare/v0.39.0+openai.2.3.0.20261219...v0.40.0+openai.2.3.0.20261229) - 2026-12-29

### Added

- [**breaking**] update generated client from latest OpenAPI spec

### Other

- the list models mocks carry the pagination fields

## [0.39.0+openai.2.3.0.20261219](https://github.com/genai-rs/openai-client-base/compare/v0.38.0+openai.2.3.0.20261207...v0.39.0+openai.2.3.0.20261219) - 2026-12-19

### Added

- [**breaking**] update generated client from latest OpenAPI spec

### Fixed

- *(generate)* rename the spec's `model` schema so the client generates again

### Other

- the Live session sample carries speech_eagerness
- *(deps)* Update rust patch updates

## [0.38.0+openai.2.3.0.20261207](https://github.com/genai-rs/openai-client-base/compare/v0.37.1+openai.2.3.0.20261119...v0.38.0+openai.2.3.0.20261207) - 2026-12-07

### Added

- [**breaking**] update generated client from latest OpenAPI spec

## [0.37.1+openai.2.3.0.20261119](https://github.com/genai-rs/openai-client-base/compare/v0.37.0...v0.37.1+openai.2.3.0.20261119) - 2026-12-07

### Added

- release versions carry the OpenAI spec as build metadata; generated commits carry the bump type

### Other

- *(deps)* Update Rust crate jiff to ^1.1.0
- *(deps)* Update Rust crate serde_json to ^1.0.157
- *(deps)* Update Rust crate jiff to ^1.0.3
- *(deps)* Update Rust crate serde_with to ^3.25.0
- *(deps)* Update pre-1.0 Rust updates
- *(deps)* Update rust patch updates

## [0.37.0](https://github.com/genai-rs/openai-client-base/compare/v0.36.2...v0.37.0) - 2026-11-19

### Added

- [**breaking**] generate the client as a workspace of smaller crates behind the facade

## [0.36.2](https://github.com/genai-rs/openai-client-base/compare/v0.36.1...v0.36.2) - 2026-11-19

### Fixed

- docs that docs.rs can build (timvw-rust 0.40.0)

## [0.36.1](https://github.com/genai-rs/openai-client-base/compare/v0.36.0...v0.36.1) - 2026-11-19

### Fixed

- decode a missing required nullable field as None

## [0.36.0](https://github.com/genai-rs/openai-client-base/compare/v0.35.0...v0.36.0) - 2026-11-19

### Added

- [**breaking**] moderations answer with the classification or the CSAM result

### Other

- update generated client from latest OpenAPI spec
- stop running CI on label events

## [0.35.0](https://github.com/genai-rs/openai-client-base/compare/v0.34.4...v0.35.0) - 2026-11-18

### Added

- [**breaking**] Unix timestamps are jiff::Timestamps

## [0.34.4](https://github.com/genai-rs/openai-client-base/compare/v0.34.3...v0.34.4) - 2026-11-18

### Other

- the mock moves to its own repository; this crate is the client only

## [0.34.3](https://github.com/genai-rs/openai-client-base/compare/v0.34.2...v0.34.3) - 2026-11-18

### Added

- openai-server-base and openai-mock-server

### Fixed

- *(release)* name the release PR when several crates release together

## [0.34.2](https://github.com/genai-rs/openai-client-base/compare/v0.34.1...v0.34.2) - 2026-11-17

### Other

- *(deps)* Update Rust crate regex to 1.13.1
- *(deps)* Update Rust crate timvw-rust-runtime to ^0.4.1
- update generated client from latest OpenAPI spec
- no test or bench build of the library

## [0.34.1](https://github.com/genai-rs/openai-client-base/compare/v0.34.0...v0.34.1) - 2026-11-14

### Added

- <operation>_response functions with status and headers

### Fixed

- gate typed header impls with their feature (timvw-rust 0.30.2)

## [0.34.0](https://github.com/genai-rs/openai-client-base/compare/v0.33.0...v0.34.0) - 2026-11-14

### Added

- [**breaking**] optional logprobs and access_programs in the beta and text-done models too; migration note for 0.34
- [**breaking**] generate with timvw-rust 0.30.1; Responses input and instructions are typed

### Other

- update the OpenAPI spec from upstream
- audit markdown against the current code
- *(deps)* Update Rust crate wiremock to 0.6.5

## [0.33.0](https://github.com/genai-rs/openai-client-base/compare/v0.32.0...v0.33.0) - 2026-11-13

### Added

- [**breaking**] generate with timvw-rust 0.29.0 (runtime 0.4)

### Other

- read the mock server's accepted stream in blocking mode

## [0.32.0](https://github.com/genai-rs/openai-client-base/compare/v0.31.0...v0.32.0) - 2026-11-13

### Added

- [**breaking**] generate with timvw-rust 0.27.0 (runtime 0.3): Upload file parameters, WebAssembly

## [0.31.0](https://github.com/genai-rs/openai-client-base/compare/v0.30.0...v0.31.0) - 2026-11-13

### Added

- [**breaking**] generate with timvw-rust 0.26.0 (runtime 0.2): SecretString credentials, per-call options, API feature groups

## [0.30.0](https://github.com/genai-rs/openai-client-base/compare/v0.29.0...v0.30.0) - 2026-11-13

### Added

- [**breaking**] generate with timvw-rust 0.25.0, send through timvw-rust-runtime (tower)

### Other

- drop the unused anyhow dev-dependency
- fetch the OpenAI spec as JSON

## [0.29.0](https://github.com/genai-rs/openai-client-base/compare/v0.28.0...v0.29.0) - 2026-11-12

### Added

- [**breaking**] document the 0.29 upgrade in the README
- [**breaking**] regenerate from the OpenAI spec of 2026-11-12

### Other

- stop gating generation on downstream consumers

## [0.28.0](https://github.com/genai-rs/openai-client-base/compare/v0.27.0...v0.28.0) - 2026-11-10

### Added

- [**breaking**] mark the timvw-rust 0.22.0 regeneration as breaking

### Other

- regenerate with timvw-rust 0.22.0

## [0.27.0](https://github.com/genai-rs/openai-client-base/compare/v0.26.0...v0.27.0) - 2026-11-10

### Added

- [**breaking**] generate with timvw-rust 0.21.0
- schemaDefaultDocs and nullableUnionFields

### Other

- regenerate with timvw-rust 0.21.0
- *(deps)* Update rust patch updates
- generate with timvw-rust 0.18.0

## [0.26.0](https://github.com/genai-rs/openai-client-base/compare/v0.25.0...v0.26.0) - 2026-11-07

### Added

- [**breaking**] drop legacyModelRewrites (timvw-rust 0.17.0)

## [0.25.0](https://github.com/genai-rs/openai-client-base/compare/v0.24.0...v0.25.0) - 2026-11-07

### Added

- [**breaking**] generate with openapi-generator 7.27.0

## [0.24.0](https://github.com/genai-rs/openai-client-base/compare/v0.23.0...v0.24.0) - 2026-11-06

### Added

- [**breaking**] typed event streams and one method per media type

## [0.23.0](https://github.com/genai-rs/openai-client-base/compare/v0.22.0...v0.23.0) - 2026-11-06

### Added

- [**breaking**] the event and output-item unions are typed

## [0.22.0](https://github.com/genai-rs/openai-client-base/compare/v0.21.0...v0.22.0) - 2026-11-05

### Added

- [**breaking**] a new value no longer fails a response

## [0.21.0](https://github.com/genai-rs/openai-client-base/compare/v0.20.0...v0.21.0) - 2026-11-04

### Added

- [**breaking**] integers are i64 unless the spec says format: int32

## [0.20.0](https://github.com/genai-rs/openai-client-base/compare/v0.19.0...v0.20.0) - 2026-11-04

### Added

- [**breaking**] stable type names, unions from the model, decoding by tag

## [0.19.0](https://github.com/genai-rs/openai-client-base/compare/v0.18.0...v0.19.0) - 2026-11-04

### Added

- [**breaking**] Default only where valid, FromStr on enums, no struct Display

### Other

- keep the prompt-cache contract independent of generated type names

## [0.18.0](https://github.com/genai-rs/openai-client-base/compare/v0.17.0...v0.18.0) - 2026-11-03

### Added

- [**breaking**] box model references only where a type contains itself

## [0.17.0](https://github.com/genai-rs/openai-client-base/compare/v0.16.1...v0.17.0) - 2026-11-03

### Added

- [**breaking**] generate with openapi-generator 7.25.0 (timvw-rust 0.3.1)

### Other

- script-free generation pipeline
- generate with timvw-rust 0.9.0, model scripts replaced by the generator
- generate with timvw-rust 0.8.0, multipart bodies rendered by the generator
- generate with timvw-rust 0.6.0, spec decisions as generator options
- compare pipeline PRs' public API against their base commit
- add public-API reference check

## [0.16.1](https://github.com/genai-rs/openai-client-base/compare/v0.16.0...v0.16.1) - 2026-10-28

### Other

- *(generator)* fix unreachable_patterns in post-processing instead of allowing it
- *(generator)* fix unused_imports in post-processing instead of allowing it
- grant shared security workflow its permissions and allow uninlined_format_args
- switch to shared genai-rs workflows
- add lib.rs example
- add mocked-HTTP smoke tests
- drop the public-API census gate from this PR
- fail on rustdoc warnings, add docs.rs metadata and Renovate lockfile maintenance
- *(renovate)* move security-update settings into vulnerabilityAlerts

## [0.16.0](https://github.com/genai-rs/openai-client-base/compare/v0.15.0...v0.16.0) - 2026-10-27

### Added

- `rustls` (default) and `native-tls` pass-through features so HTTPS works out of the box; see the README "TLS" section
- standalone generated API change reports in the generation workflow

### Changed

- **Breaking:** change 60 previously optional and 3 previously required public field types to nested `Option`, preserving omitted, explicit `null`, and concrete values where the generated model permits them. See [MIGRATION-0.16.md](MIGRATION-0.16.md).
- **Breaking:** make streamed chat choice `finish_reason` optional to accept the final audio update that omits it; explicit `null` remains distinct from omission.

### Fixed

- identify requests with the crate name and version in the `User-Agent` header instead of the generator default
- sanitize dotted string enum variants during generation
- preserve webhook and multipart APIs and the distinct prompt-cache request model during generation
- pin the downstream consumer check to the accepted wrapper revision

### Other

- exclude generated docs, the spec and the pipeline scripts from the published package
- fix README MSRV (1.88), usage snippet and pipeline links
- run cargo-deny in the security workflow and audit the committed Cargo.lock
- gate release publication behind an explicit dispatch

## [0.15.0](https://github.com/genai-rs/openai-client-base/compare/v0.14.0...v0.15.0) - 2026-10-03

### Fixed

- avoid rustdoc memory exhaustion during release preparation
- handle recursive schemas during client generation
- restore upstream OpenAPI client generation
- restore defaults removed by unscoped enum matching
- [**breaking**] keep generated API errors small and preserve enum defaults

### Other

- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate serde_with to ^3.24.0
- *(deps)* Update astral-sh/setup-uv action to v10.2.0
- avoid rustdoc runner shutdown during client checks
- *(deps)* Update Rust crate reqwest to ^0.13.5
- *(deps)* Update rust minor updates
- *(deps)* Update astral-sh/setup-uv action to v10
- provision memory for generated documentation checks
- validate generation on review branches without publishing
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate serde_with to ^3.22.0
- *(deps)* Update mozilla-actions/sccache-action action to v0.0.11
- *(deps)* Update rust patch updates
- *(deps)* Update astral-sh/setup-uv action to v9
- *(deps)* Update rust patch updates
- *(deps)* Update Rust crate tokio to ^1.53.0
- *(deps)* Update astral-sh/setup-uv action to v8.3.2

## [0.14.0](https://github.com/genai-rs/openai-client-base/compare/v0.13.0...v0.14.0) - 2026-07-10

### Fixed

- *(generate)* unblock client generation for the grown OpenAI spec

### Other

- *(deps)* Update astral-sh/setup-uv action to v8.3.0
- *(deps)* Update Rust crate anyhow to ^1.0.103
- *(deps)* Update actions/cache action to v6
- *(deps)* Update rust patch updates to ^3.9.3
- *(deps)* Update github-actions to v7
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update rust patch updates to ^3.9.2
- update generated client from latest OpenAPI spec
- *(deps)* Update rust minor updates to ^3.21.0
- *(deps)* Update github-actions to v8.2.0
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate reqwest to ^0.13.4
- update generated client from latest OpenAPI spec
- *(deps)* Update rust patch updates

## [0.13.0](https://github.com/genai-rs/openai-client-base/compare/v0.12.0...v0.13.0) - 2026-05-22

### Fixed

- generic recursive type detection in code generator

### Other

- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- rename deprecated app-id to client-id in create-github-app-token
- *(deps)* Update Rust crate serde_with to ^3.20.0
- *(deps)* Update Rust crate tokio to ^1.52.3
- *(deps)* Update Rust crate serde_with to ^3.19.0
- *(deps)* Update astral-sh/setup-uv action to v8
- *(deps)* Update Rust crate reqwest to ^0.13.3
- *(deps)* Update mozilla-actions/sccache-action action to v0.0.10
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate tokio to ^1.52.1
- *(deps)* Update actions/github-script action to v9
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec

## [0.12.0](https://github.com/genai-rs/openai-client-base/compare/v0.11.1...v0.12.0) - 2026-04-10

### Other

- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate tokio to ^1.51.0
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update actions/create-github-app-token action to v3
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate bon to ^3.9.1
- *(deps)* Update Rust crate serde_with to ^3.18.0
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update rust minor updates
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- enable bot-driven auto-merge for generated PRs
- update generated client from latest OpenAPI spec

## [0.11.1](https://github.com/genai-rs/openai-client-base/compare/v0.11.0...v0.11.1) - 2026-02-24

### Other

- update generated client from latest OpenAPI spec

## [0.11.0](https://github.com/genai-rs/openai-client-base/compare/v0.10.1...v0.11.0) - 2026-02-23

### Fixed

- remove impl Default from enums referencing non-Default types
- resolve 9 compilation errors in Generate Client workflow
- only hoist unions with complex types and use CamelCase names
- skip hoisting nullable wrapper unions (anyOf with null variant)
- hoist inline oneOf/anyOf into named schemas to prevent generator NPE
- auto-title unnamed oneOf/anyOf variants to prevent generator NullPointerException

### Other

- *(deps)* Update Rust crate anyhow to ^1.0.102
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate bon to ^3.9.0
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update rust patch updates

## [0.10.1](https://github.com/genai-rs/openai-client-base/compare/v0.10.0...v0.10.1) - 2026-02-08

### Other

- bump MSRV to 1.88

## [0.10.0](https://github.com/genai-rs/openai-client-base/compare/v0.9.0...v0.10.0) - 2026-01-30

### Other

- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- enable reqwest query feature
- *(deps)* Update rust minor updates
- Remove schema backfills and tolerate missing refs
- Fix missing schemas in generation
- *(deps)* Update rust patch updates
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate tokio-util to ^0.7.18
- *(deps)* Update rust patch updates
- *(deps)* Update github-actions
- *(deps)* Update Rust crate reqwest to ^0.12.26
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec

## [0.9.0](https://github.com/genai-rs/openai-client-base/compare/v0.8.1...v0.9.0) - 2025-12-15

### Fixed

- automatically track and handle simplified type references

### Other

- Fix generation for string union variants
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate serde_with to ^3.16.1
- update generated client from latest OpenAPI spec
- Strip match arms for simplified schema variants
- Stop requiring yaml in fix_simplified_type_references
- Fix simplified schema tracking for generator
- *(deps)* Update actions/checkout action to v6

## [0.8.1](https://github.com/genai-rs/openai-client-base/compare/v0.8.0...v0.8.1) - 2025-11-18

### Other

- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate serde_with to ^3.16.0
- handle numeric enum variants in generator
- preserve deps during client generation (genai-79a0)
- update generated client from latest OpenAPI spec
- *(deps)* Update Rust crate tokio-util to ^0.7.17

## [0.8.0](https://github.com/genai-rs/openai-client-base/compare/v0.7.0...v0.8.0) - 2025-11-02

### Fixed

- add Rust 1.91.0 derivable_impls lint to allow list (genai-rs-42)
- normalize schema names with hyphens in OpenAPI spec (genai-rs-42)

### Other

- update generated client from latest OpenAPI spec
- update generated lib.rs with derivable_impls allow (genai-rs-42)
- *(deps)* Update rust patch updates
- improve dependency version clarity (genai-rs-13)
- *(deps)* Update rust patch updates
- update generated client from latest OpenAPI spec
- *(deps)* disable Cargo.lock-only updates from Renovate
- *(deps)* Update Rust crate tokio to v1.48.0
- *(deps)* Update Rust crate reqwest to v0.12.24

## [0.7.0](https://github.com/genai-rs/openai-client-base/compare/v0.6.0...v0.7.0) - 2025-10-13

### Fixed

- add fix_tool_enum_tagging.py to generation pipeline
- prevent fix_untagged_unions from overwriting fix_tool_enum_tagging

### Other

- update generated client from latest OpenAPI spec

## [0.6.0](https://github.com/genai-rs/openai-client-base/compare/v0.5.0...v0.6.0) - 2025-10-12

### Fixed

- Apply enum tagging fixes to 43 model files - fixes tool calling and many other API features by changing conflicting `#[serde(tag = "type")]` to `#[serde(untagged)]`

## [0.5.0](https://github.com/genai-rs/openai-client-base/compare/v0.4.0...v0.5.0) - 2025-10-12

### Fixed

- implement file upload handling for optional binary parameters
- simplify git_release_body template to use changelog variable
- *(renovate)* remove invalid renovateVersion config option
- *(renovate)* pin to v41.124.1 to avoid Cargo artifact update issue
- add rust-version to avoid Renovate Rust 1.90 compatibility issue
- remove custom branchPrefix from renovate config

### Other

- update generated client from latest OpenAPI spec
- Fix tool and union enum serialization conflicts (43 files)
- *(deps)* Update rust minor updates
- *(deps)* Update rust patch updates
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(deps)* Update astral-sh/setup-uv action to v7
- Apply cargo fmt to all generated code
- Revert to code patching approach for optional file uploads
- Disable required PR reviews in branch protection
- update generated client from latest OpenAPI spec
- remove decorative emoji from README
- *(deps)* migrate config renovate.json5
- *(deps)* Update mozilla-actions/sccache-action action to v0.0.9
- *(deps)* Update github-actions
- align renovate config with library defaults

## [0.4.0](https://github.com/genai-rs/openai-client-base/compare/v0.3.0...v0.4.0) - 2025-10-02

### Other

- disable PR review requirement
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- install rustfmt/clippy for generator
- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec

## [0.3.0](https://github.com/genai-rs/openai-client-base/compare/v0.2.0...v0.3.0) - 2025-09-18

### Added

- auto derive display for serializable structs
- auto-generate display impls for untagged unions

### Fixed

- regenerate file expiration display impl
- *(workflow)* correct typo 'didname' -> 'name' in security workflow
- populate streaming event enums from inline discriminated unions; correct Assistant/Run/RunStep/Message stream enums; fix ConversationItem derives

### Other

- update generated client from latest OpenAPI spec
- update generated client from latest OpenAPI spec
- *(workflow)* remove .openapi-generator/** from add-paths to prevent PR step failure
- align with langfuse-client-base
- improve workflow
- improve workflow
- make generation idempotent; commit updated untagged content enums and minor model normalizations
- generic fixes for streaming + enums; targeted cleanups for chat content helpers; robust enum derive normalization; fallback serde_json::Value for missing inline anyOf variants; adjust constructors
- re-run generation pipeline; apply generic enum/streaming fixes across models
- add generic enum attribute fixer and integrate into generation pipeline; no more one-off edits

## [0.2.0](https://github.com/genai-rs/openai-client-base/compare/v0.1.3...v0.2.0) - 2025-09-12

### Added

- auto-detect mixed tagged unions (string + object) as untagged enums

### Fixed

- correct acronym casing for mixed union variant types (MCP->Mcp) in untagged union synthesis
- traverse property/array unions and generalize allOf aliasing; repair empty enums and mixed tool_choice union

### Other

- regenerate with mixed-union auto-detection; pipeline builds cleanly
- explicitly set allow_fork_syncing=false on main
- explicitly set lock_branch=false on main
- explicitly block branch creations on main
- explicitly disallow force pushes on main
- explicitly disallow deletions on main
- require conversation resolution on main
- fix topics format and branch protection (min supported), enable admin override via enforce_admins=false
- add job timeout (30m) to avoid indefinite hangs on crates.io wait

## [0.1.3](https://github.com/genai-rs/openai-client-base/compare/v0.1.2...v0.1.3) - 2025-09-11

### Other

- post-step to sync GitHub release notes from CHANGELOG.md (ensures populated notes)

## [0.1.2](https://github.com/genai-rs/openai-client-base/compare/v0.1.1...v0.1.2) - 2025-09-11

### Other

- make sccache non-fatal and avoid GitHub artifact cache; enable only if server starts
- allow optional PAT via GH_RELEASE_TOKEN to create tags/releases (work around 403 on protected tags)
- add concurrency to generate-client and release-plz workflows (cancel older runs)
- add concurrency to generate-client and release-plz workflows (cancel older runs)

## [0.1.1](https://github.com/genai-rs/openai-client-base/compare/v0.1.0...v0.1.1) - 2025-09-11

### Other

- *(Cargo.toml)* add documentation link to docs.rs
- *(release-plz)* fix GitHub release body template to use per-release changelog; remove workflow changelog patch step
- release version 0.1.0

## [0.1.0](https://github.com/genai-rs/openai-client-base/releases/tag/v0.1.0) - 2025-09-11

### Added

- auto-detect untagged unions from OpenAPI spec
- add release ***REMOVED*** and repository configuration
- add cargo fmt to generation pipeline
- upgrade to latest version of openai spec

### Fixed

- Consolidate post-generation fixes into automated pipeline
- handle nullable fields and Default trait implementation
- improve code generation pipeline and reduce compilation errors
- improve untagged unions script with proper casing and type resolution
- sanitize variant names in untagged unions to be valid Rust identifiers
- add proper Python environment handling for all fix scripts in CI
- convert untagged anyOf unions to proper Rust enums
- suppress clippy warnings in generated code
- update enum variant names to use proper Rust casing conventions
- make enum acronym handling generic and future-proof
- all empty enums are patched now
- empty enums
- empty enums
- add missed failes
- attempts to make ci work again
- typo
- also update newly expected helper functions
- ptimize patching

### Other

- *(README)* switch license badge to GitHub license badge to match langfuse style
- *(README)* fix license badge to static MIT/Apache-2.0 since crate not yet on crates.io
- enable release-plz and clean pyc; remove legacy release workflow; rename crate to kebab-case (openai-client-base)
- release-plz for now
- *(generate)* restrict PR detection and commit to generated artifacts only (src, docs, Cargo.*, stainless.yaml, .openapi-generator)
- *(generate)* prevent pycache from triggering PRs
- *(generate)* disable uv caching to avoid 'No file matched to **/uv.lock' error on GitHub Actions
- *(generate)* install ripgrep for patch script; set OPENAPI_GENERATOR_LOG_LEVEL=error during generation
- default to light clean (remove target/*/build) and add FULL_CARGO_CLEAN=1 opt-in; update docs
- when SKIP_CARGO_CLEAN=1, perform light clean of target/*/build to avoid stale build-script outputs (fixes mime_guess OUT_DIR errors)
- add SKIP_CARGO_CLEAN env var to optionally skip cargo clean during generation
- make openapi-generator log level configurable via OPENAPI_GENERATOR_LOG_LEVEL (default: info); document in PIPELINE.md
- fix generated code to compile cleanly
- Update README and add PIPELINE documentation
- extract shared utilities into utils.py module
- regenerate client with fixed untagged unions
- standardize on uv for all Python operations
- disable release-plz workflow temporarily
- update README with formatting details and generation process
- apply cargo fmt to fix CI formatting check
- update README to document post-processing steps in generation pipeline
- preserve custom files from OpenAPI generator overwrites
- Initial repository setup with OpenAI client generation pipeline

# Generation regression checks

Run the generation script tests with:

```sh
uv run --with pyyaml python -m unittest discover -s scripts/tests -v
```

`generate.sh` downloads OpenAI's current published specification and validates
it before running the generator. Missing `$ref` targets stop generation and
must be corrected upstream. Generated Rust is limited to `src/apis` and
`src/models` during cleanup; integration tests under `tests` must survive
regeneration. Run `cargo test --all-features` and
`cargo clippy --all-targets --all-features -- -D warnings` after generation.

## Response-error storage

The shared `Error<T>::ResponseError` payload is boxed by the generator (always,
since timvw-rust 0.21.0; it was the `boxResponseError` option before), in the
enum and in every generated constructor expression. It leaves response schemas, JSON decoding,
status codes, raw bodies, and other error variants unchanged.

This fixes `clippy::result_large_err` when an endpoint's typed error response
makes the shared error enum large; `tests/response_errors.rs` checks that
error size stays constant as response schemas grow.

The public variant is `ResponseError(Box<ResponseContent<T>>)`. Code
constructing the variant must use `Error::ResponseError(Box::new(response))` or
`response.into()`. Field access in match arms that bind the payload works
through dereferencing. Nested struct patterns such as
`Error::ResponseError(ResponseContent { status, .. })` must first bind the box
and then destructure `*response`. Moving the entire response out also requires
`*response`. Each HTTP error response allocates one box.

The Generate Client workflow defaults manual runs to validation only. Run it on
a review branch without `publish` to exercise downloading, generation, build,
lint, tests, and formatting without updating the bot branch.
Publishing is restricted to `main`, either on schedule or with `publish: true`.

## Renamed schemas

`schemaRenames` renames a component schema before generation when the upstream
spec has two different schemas that get the same Rust name. The generator does
not pick one of them; the entry says what one is called instead.

- `model=ImageModel`: since 2026-12-09 the spec has `Model` (the model object of
  `GET /models`) and `model` (a plain string, the model an image response names
  in `ImagesResponse`, `ImageGenCompletedEvent` and `ImageEditCompletedEvent`).
  Both are `Model` in `model.rs`. Renamed, `Model` stays the struct and
  `ImageModel`, only a string, has no type of its own: the `model` fields of
  those image types are `Option<String>`.

An entry whose schema is no longer in the spec fails generation: remove it then.

## Model rewrites

None. Unions, `Default`, `Display` and imports are decided by the generator's
model-level rules. The transitional `legacyModelRewrites` (Java ports of the
scripts that used to run here) was turned off in 0.26.0 and removed from
timvw-rust 0.17.0.

Since timvw-rust 0.21.0 the baseline renderings this crate used to switch on
(`boxOnlyCycles`, `defaultOnlyWhereValid`, `enumFromStr`, `noStructDisplay`,
`integersAsI64`, `qualifiedInlineNames`, `modelUnions`, `unionDispatch`,
`openEnums`, `schemaDefaultDocs`, `nullableUnionFields`, and
`boxResponseError`) are always applied and no longer options: setting one fails
generation, so `generator-config.json` does not list them.

Three options are not set:

- `pruneAllHelpers`: `tests/oa06_postprocess_wire.rs` includes
  `src/apis/multipart_helper.rs` and calls one helper; without the helpers kept
  on purpose, the others are unused there and clippy `-D warnings` fails.
- `typedEnumParameters` (66 functions take enums instead of `&str`) and
  `deprecatedAttributes` (45 `#[deprecated]` marks) change the public API of
  this crate, so they come with a breaking release.

The generator's README shows what each option renders ("Renderings from the
generator comparison").

## Documentation build

Run `cargo doc --no-deps --all-features` on a machine with sufficient memory
when checking the generated Rust documentation. Rustdoc's synthetic trait
collection for this large generated client exceeded 18 GiB locally. GitHub's
standard Linux runners repeatedly stopped during this step, even with swap,
before reaching tests, formatting, and clippy. CI therefore checks the client
with build, tests, formatting, and clippy; the generated Markdown documentation
remains part of the reproducible generation output.

## Release API compatibility

Release-plz also invokes rustdoc through `cargo-semver-checks` to generate JSON
for API comparison. The release workflow repeatedly stopped in that phase with
exit 143 and a runner shutdown signal, including [October 2](https://github.com/genai-rs/openai-client-base/actions/runs/37058999261)
and [October 3](https://github.com/genai-rs/openai-client-base/actions/runs/37108040310).
Those logs do not contain memory measurements or establish the exact shutdown
cause. A local reproduction with cargo-semver-checks 0.50.0 and one build job
exceeded 18 GiB RSS while rustdoc was generating the current client's JSON.
This exceeds the [16 GB RAM of standard public Linux runners](https://docs.github.com/en/actions/reference/runners/github-hosted-runners).

The package-specific `semver_check = false` in `release-plz.toml` keeps release
preparation from invoking this resource-intensive analysis. Version selection
still follows conventional commits, and publication still verifies the crate
build. Automatic API breaking-change detection is unavailable, so review API
changes and the proposed version before merging a release PR. Mark breaking
changes with `!` or a `BREAKING CHANGE:` footer, or adjust the release version
manually. The release PR body includes this review requirement.

On a machine with sufficient memory, install cargo-semver-checks and run
`CARGO_BUILD_JOBS=1 cargo semver-checks check-release --baseline-version <latest-published-version>`. Restore automated
checks when rustdoc's memory usage improves or a suitable runner is available.
To validate release preparation without publishing or updating a GitHub PR,
run `release-plz update` in a disposable clone; it updates only that clone's
version, lockfile, and changelog.

## Version bump and spec build metadata

The nightly generated-client commit carries a conventional-commit type, the
stronger of two (`scripts/api_commit_type.py`):

- from the API change report on the spec (`commit_type` in `report.json`):
  `feat!` when an operation, model, enum value or generated file was removed, an
  operation was renamed, or a field's requiredness changed;
- from the public Rust API against the base commit (`check_public_api.sh`):
  `feat!` when a model, function, field, enum variant, trait impl or derive is
  gone, or a signature, field type or variant payload changed. An operation that
  only gains optional parameters is not breaking, since it is called through its
  builder.

Any other covered change is `feat`, and `chore` means nothing covered changed. The repository rebase-merges, so this
commit message, not the PR title, is what release-plz bumps from. On 0.x,
`feat!` releases a new minor version and the others a patch. The
comparison is limited evidence: it counts, for example, a new field of a struct
with public fields as `feat`, although it breaks struct literals. Fix the type in the commit before
merging when the review disagrees.

Releases carry the spec they were generated from as semver build metadata:
`<version>+openai.<info.version>.<YYYYMMDD>`, e.g. `0.38.0+openai.2.3.0.20261119`.
OpenAI often changes the spec without changing `info.version`, hence the date.
`scripts/openai_version.py record` (run by `generate.sh` when `openapi.json`
differs from the committed one) stores both under `[package.metadata.openai]`
in Cargo.toml. `.github/workflows/release-version-metadata.yml` runs
`scripts/openai_version.py stamp` on the release-plz PR: it appends the metadata
to `[workspace.package] version`, keeps the `=` pins of `[workspace.dependencies]`
on the plain version, updates the workspace crates in Cargo.lock and the new
CHANGELOG entry, and pushes that as a `github-actions[bot]` commit (release-plz
keeps updating a PR whose extra commits are by bots). It also replaces the version
release-plz chose (which still carries the previous release's metadata) in the
release PR's title and body (`openai_version.py pr-text`). The metadata is never
added on main: release-plz orders versions including build metadata, and
crates.io rejects a version that differs from a published one only in build
metadata. langfuse-client-base uses the same shape (`+langfuse.…`).

# openai-client-base 0.39.0 → 0.40.0: the model list is paginated

This release generates with `timvw-rust` 0.43.0 (unchanged) from the OpenAI spec at
[`62d7cac5`](https://github.com/openai/openai-openapi/blob/62d7cac5fbb5ed2cc44ebe113812ed4b490a18a4/openapi.json)
(2026-12-23). The census is `api-diff-0.39.0-to-0.40.0.json`.

## What changes

Breaking:

- **`models::ListModelsResponse`** gains the pagination fields `first_id: Option<String>`, `last_id: Option<String>`
  and `has_more: bool`, which the spec requires. `ListModelsResponse::new` takes them as arguments, the builder
  requires `has_more`, and struct literals need all three.
- **`models_api::list_models` fails on an answer without `has_more`**, with `Error::Serde`. OpenAI's spec requires the
  field; a server that only imitates the OpenAI API may leave it out. A missing `first_id` or `last_id` decodes as
  `None`.
- **`models_api::ListModelsError`** gains `Status400(ErrorResponse)`, for an `after` that is no longer visible. A
  `match` without a wildcard arm needs it.
- **The `Text(String)` variant of eleven unions is now `String(String)`**: `PersonalityEnum`, `ReasoningModeEnum`,
  `ResponseSteerErrorCode`, `ResponseSteerPendingReason`, `MisalignmentErrorType`, their `Beta*` twins, and
  `VoiceIdsOrCustomVoice`. Neither their schemas nor the JSON changed: the generator names the variant differently
  because of the new pagination schemas elsewhere in the spec. `From<String>`, `From<&str>` and `new_text` work as
  before.
- **New public fields**, which break struct literals without `..Default::default()` (`Project` and `LiveSessionUsage`
  have no `Default`; use `new` or the builder):
  - `access_programs` on `Project` and `ProjectUpdateRequest`;
  - `gain_db: Option<f64>` on `LiveInitialSessionAudioOutputParam`;
  - `video_seconds: Option<i64>` on `LiveSessionUsage`.

Additive:

- **`list_models` takes `limit`, `order` and `after`.** All are optional, so existing calls compile unchanged. The
  default limit is 10,000 models.
- **Access programs of a project**: `PublicProjectAccessPrograms` and `PublicProjectCyberAccess` to read them,
  `UpdateProjectAccessProgramsParam` and `ProjectCyberAccessParam` to change them.
- **Model id** in the spec's lists: `gpt-6.2-cyber`. The field is a string in Rust; nothing changes in the types.
- Documentation comments.

Not changed in Rust: the spec writes 28 single-value `enum`s as `const`; the generated code is the same.

## Upgrading

Code that only calls `list_models` and reads `data` does not change. To read the list in pages:

<!-- not compiled: a fragment -->
```rust
let mut all = Vec::new();
let mut after: Option<String> = None;
loop {
    let page = models_api::list_models()
        .configuration(&config)
        .limit(100)
        .maybe_after(after.as_deref())
        .call()
        .await?;
    all.extend(page.data);
    match page.last_id {
        Some(last_id) if page.has_more => after = Some(last_id),
        _ => break,
    }
}
```

A mocked model list needs `"has_more": false`, and `first_id` and `last_id` to be complete.

Rename the variant where you match on one of the eleven unions, and prefer `From` to construct one:

<!-- not compiled: before/after fragments -->
```rust
// Before
if let PersonalityEnum::Text(name) = &personality { /* ... */ }

// After
if let PersonalityEnum::String(name) = &personality { /* ... */ }

// Both
let personality = PersonalityEnum::from("friendly");
```

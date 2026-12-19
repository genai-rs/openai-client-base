# CreateAgentSessionParams

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**environment** | Option<[**models::EnvironmentParam**](EnvironmentParam.md)> |  | [optional]
**events** | Option<[**Vec<models::SessionInputParam>**](SessionInputParam.md)> | Initial events may contain a set_outcome command, a message, or both in that order. Supply a message in either input or events, never both. | [optional]
**expires_after** | Option<[**models::SessionExpirationParam**](SessionExpirationParam.md)> | Inactivity timeout. Send null to disable expiration. If session expiration is unavailable, omit this field. Even null is rejected. | [optional]
**review** | Option<[**models::SessionReviewParam**](SessionReviewParam.md)> |  | [optional]
**spend_control** | Option<[**models::SessionBudgetControlParams**](SessionBudgetControlParams.md)> | Optional spending limit in USD cents. Omission or null creates an unlimited session. | [optional]
**metadata** | Option<**std::collections::HashMap<String, String>**> | Up to 16 string key-value pairs, with keys up to 64 and values up to 512 characters. Omission or null defaults to an empty map. | [optional]
**agent** | Option<[**models::BetaSessionAgentParam**](BetaSessionAgentParam.md)> |  | [optional]
**agent_id** | Option<**String**> | The ID of an agent saved in your project or published by OpenAI. Omit `agent` to use its settings unchanged. | [optional]
**vault_ids** | Option<**Vec<String>**> | The IDs of vaults made available to the session. | [optional]
**input** | Option<[**models::CreateSessionInputParam**](CreateSessionInputParam.md)> | Initial input to submit when the session is created. A string is shorthand for a single user message. Required when `environment.type` is `none`, or when `stream` is `true` for an environment that is not `self_hosted`; optional for self-hosted and non-streaming execution environments. | [optional]
**access_programs** | Option<[**models::AccessProgramsParam2**](AccessProgramsParam2.md)> |  | [optional]
**prompt_cache_options** | Option<[**models::PromptCacheOptionsParam2**](PromptCacheOptionsParam2.md)> | Default prompt cache lifetime for turns in this session. Omit to use the model default. | [optional]
**stream** | Option<**bool**> | Whether to stream session events as server-sent events. Defaults to `false`. | [optional]
**stream_options** | Option<[**models::SessionStreamOptionsParam**](SessionStreamOptionsParam.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# SessionResource

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**outcome** | Option<[**models::SessionOutcomeResource**](SessionOutcomeResource.md)> | The outcome configured by input events, if any. | [optional]
**access_programs** | Option<[**models::AccessProgramsResource**](AccessProgramsResource.md)> |  | [optional]
**prompt_cache_options** | Option<[**models::PromptCacheOptionsResource**](PromptCacheOptionsResource.md)> | Default prompt cache lifetime for turns in this session, when configured. | [optional]
**review** | Option<[**models::SessionReviewResource**](SessionReviewResource.md)> |  | [optional]
**spend_control** | [**models::SessionBudgetControlResource**](SessionBudgetControlResource.md) |  | 
**metadata** | **std::collections::HashMap<String, String>** | Custom string key-value pairs attached to the session. | 
**id** | **String** | The ID of the session. | 
**object** | **Object** | The object type. Always `agent.session`.  Defaults to `\"agent.session\"`. (enum: agent.session) | 
**created_at** | **i64** | The Unix timestamp, in seconds, when the session was created. | 
**last_active_at** | **i64** | The Unix timestamp, in seconds, when the session was last active. | 
**expires_after** | Option<[**models::SessionExpirationResource**](SessionExpirationResource.md)> | Inactivity timeout, or null if the session does not expire. | [optional]
**status** | [**models::SessionStatusResource**](SessionStatusResource.md) |  | 
**required_actions** | [**Vec<models::SessionRequiredActionResource>**](SessionRequiredActionResource.md) | Actions that must be completed before the session can continue. | 
**error** | Option<**String**> | The error that caused the session to fail, if any. | 
**agent** | [**models::SessionAgentResource**](SessionAgentResource.md) |  | 
**environment** | [**models::EnvironmentResource**](EnvironmentResource.md) |  | 
**vault_ids** | **Vec<String>** | The IDs of vaults made available to the session. | 
**usage** | Option<[**models::TokenUsageResource**](TokenUsageResource.md)> | Best-effort token usage for the session, including its subagents, or null if unknown. Recorded usage may change. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



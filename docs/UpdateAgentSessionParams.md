# UpdateAgentSessionParams

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**expires_after** | Option<[**models::SessionExpirationParam**](SessionExpirationParam.md)> | Inactivity timeout. Send null to disable expiration. If session expiration is unavailable, omit this field. Even null is rejected. | [optional]
**access_programs** | Option<[**models::AccessProgramsUpdateParam**](AccessProgramsUpdateParam.md)> | Cyber program for subsequent turns. Send null to restore the model default. | [optional]
**prompt_cache_options** | Option<[**models::PromptCacheOptionsParam2**](PromptCacheOptionsParam2.md)> | Default prompt cache lifetime for future turns. Send null to clear the session default. | [optional]
**vault_ids** | Option<**Vec<String>**> | Replaces the session's referenced vaults. Omit to retain them; null or [] clears them. | [optional]
**review** | Option<[**models::SessionReviewParam**](SessionReviewParam.md)> |  | [optional]
**spend_control** | Option<[**models::SessionBudgetControlParams**](SessionBudgetControlParams.md)> | Omit to retain the limit; null or a null limit removes it without resetting spend. | [optional]
**agent** | Option<[**models::UpdateSessionAgentParam**](UpdateSessionAgentParam.md)> |  | [optional]
**metadata** | Option<**std::collections::HashMap<String, String>**> | Replaces all metadata. Omit to leave unchanged, or pass null or {} to clear it. Up to 16 string key-value pairs, with keys up to 64 and values up to 512 characters. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



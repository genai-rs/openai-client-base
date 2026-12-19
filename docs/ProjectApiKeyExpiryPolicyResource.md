# ProjectApiKeyExpiryPolicyResource

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object** | **Object** | Defaults to `\"project.api_key_expiry_policy\"`. (enum: project.api_key_expiry_policy) | 
**max_expiry_seconds** | Option<**i64**> | The project's saved limit in seconds, even if the organization sets a shorter limit. This value is null if the project has no limit or expiry policies are disabled. | 
**effective_max_expiry_seconds** | Option<[**models::EffectiveApiKeyExpiryLimit**](EffectiveApiKeyExpiryLimit.md)> |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



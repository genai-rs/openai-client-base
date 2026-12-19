# OrganizationApiKeyExpiryPolicyResource

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object** | **Object** | Defaults to `\"organization.api_key_expiry_policy\"`. (enum: organization.api_key_expiry_policy) | 
**max_expiry_seconds** | Option<**i64**> | When you create a key or update its expiration, the key must expire within this many seconds. If null, this policy does not require expiration. Changing the limit does not change existing expiration dates. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



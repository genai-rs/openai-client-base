# ProjectServiceAccountApiKey

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**spend_limit** | Option<[**models::SpendLimit**](SpendLimit.md)> |  | [optional]
**object** | **Object** | The object type, which is always `organization.project.service_account.api_key` (enum: organization.project.service_account.api_key) | 
**value** | **String** |  | 
**name** | **String** |  | 
**created_at** | **jiff::Timestamp** |  | 
**expires_at** | Option<**jiff::Timestamp**> | The Unix timestamp (in seconds) when the API key expires, or null if it does not expire. | [optional]
**id** | **String** |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



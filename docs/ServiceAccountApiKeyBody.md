# ServiceAccountApiKeyBody

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**spend_limit** | Option<[**models::ApiKeySpendLimitBody**](ApiKeySpendLimitBody.md)> |  | [optional]
**object** | **Object** | The object type, which is always `organization.project.service_account.api_key`  Defaults to `\"organization.project.service_account.api_key\"`. (enum: organization.project.service_account.api_key) | 
**value** | **String** | The unredacted API key value. | 
**name** | **String** | The name of the API key. | 
**created_at** | **jiff::Timestamp** | The Unix timestamp (in seconds) when the API key was created. | 
**expires_at** | Option<**jiff::Timestamp**> | The Unix timestamp (in seconds) when the API key expires, or null if it does not expire. | [optional]
**id** | **String** | The identifier of the API key. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



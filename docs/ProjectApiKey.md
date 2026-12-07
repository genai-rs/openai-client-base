# ProjectApiKey

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**spend_limit** | Option<[**models::SpendLimit**](SpendLimit.md)> |  | [optional]
**object** | **Object** | The object type, which is always `organization.project.api_key` (enum: organization.project.api_key) | 
**redacted_value** | **String** | The redacted value of the API key | 
**name** | **String** | The name of the API key | 
**created_at** | **jiff::Timestamp** | The Unix timestamp (in seconds) of when the API key was created | 
**status** | [**models::ProjectApiKeyStatus**](ProjectApiKeyStatus.md) |  | 
**deleted_at** | Option<**jiff::Timestamp**> | The Unix timestamp (in seconds) when the key was revoked, or null if unavailable. | [optional]
**expires_at** | Option<**jiff::Timestamp**> | The Unix timestamp (in seconds) when the API key expires, or null if it does not expire. | [optional]
**last_used_at** | Option<**jiff::Timestamp**> | The Unix timestamp (in seconds) of when the API key was last used. | 
**id** | **String** | The identifier, which can be referenced in API endpoints | 
**owner_project_access** | **OwnerProjectAccess** | Whether the API key's owner currently has effective access to the project. (enum: active, inactive) | 
**owner** | [**models::ProjectApiKeyOwner**](ProjectApiKeyOwner.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



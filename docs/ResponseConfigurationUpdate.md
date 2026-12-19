# ResponseConfigurationUpdate

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** | The unique ID of the configuration update item. | 
**r#type** | **Type** | The item type. Always `configuration_update`.  Defaults to `\"configuration_update\"`. (enum: configuration_update) | 
**reasoning** | Option<[**models::ResponseConfigurationUpdateReasoning**](ResponseConfigurationUpdateReasoning.md)> |  | [optional]
**text** | Option<[**models::ResponseConfigurationUpdateText**](ResponseConfigurationUpdateText.md)> |  | [optional]
**tools** | Option<[**models::ConfigurationToolUpdate**](ConfigurationToolUpdate.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



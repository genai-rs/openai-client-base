# BetaResponseConfigurationUpdate

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent** | Option<[**models::BetaAgentTag**](BetaAgentTag.md)> |  | [optional]
**id** | **String** | The unique ID of the configuration update item. | 
**r#type** | **Type** | The item type. Always `configuration_update`.  Defaults to `\"configuration_update\"`. (enum: configuration_update) | 
**reasoning** | Option<[**models::BetaResponseConfigurationUpdateReasoning**](BetaResponseConfigurationUpdateReasoning.md)> |  | [optional]
**text** | Option<[**models::BetaResponseConfigurationUpdateText**](BetaResponseConfigurationUpdateText.md)> |  | [optional]
**tools** | Option<[**models::BetaConfigurationToolUpdate**](BetaConfigurationToolUpdate.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



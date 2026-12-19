# BetaAdditionalTools

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent** | Option<[**models::BetaAgentTag**](BetaAgentTag.md)> |  | [optional]
**r#type** | **Type** | The type of the item. Always `additional_tools`.  Defaults to `\"additional_tools\"`. (enum: additional_tools) | 
**id** | **String** | The unique ID of the additional tools item. | 
**role** | [**models::BetaMessageRole**](BetaMessageRole.md) |  | 
**tools** | [**Vec<models::BetaReplayTool>**](BetaReplayTool.md) | The additional tool definitions made available at this item. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



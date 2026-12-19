# BetaResponsesWebSocketUserMessage

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | Option<**Type**> |  (enum: message) | [optional]
**role** | **Role** |  (enum: user) | 
**content** | [**models::BetaResponsesWebSocketUserMessageContent**](BetaResponsesWebSocketUserMessageContent.md) |  | 
**agent** | Option<[**models::BetaAgentTag**](BetaAgentTag.md)> | The agent that produced this item. | [optional]
**status** | Option<**Status**> | The status of the item, populated when items are returned via API. (enum: in_progress, completed, incomplete) | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



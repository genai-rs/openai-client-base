# BetaInputMessageResource

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** | The unique ID of the message input.  | 
**agent** | Option<[**models::BetaAgentTag**](BetaAgentTag.md)> | The agent that produced this item. | [optional]
**r#type** | **Type** | The type of the message input. Always set to `message`.  (enum: message) | 
**role** | **Role** | The role of the message input. One of `user`, `system`, or `developer`.  (enum: user, system, developer) | 
**status** | Option<**Status**> | The status of item. One of `in_progress`, `completed`, or `incomplete`. Populated when items are returned via API.  (enum: in_progress, completed, incomplete) | [optional]
**content** | [**Vec<models::BetaReturnedInputContent>**](BetaReturnedInputContent.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



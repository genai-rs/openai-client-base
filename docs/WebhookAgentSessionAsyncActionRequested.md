# WebhookAgentSessionAsyncActionRequested

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** | The unique ID of the event. | 
**object** | **Object** | The object type. Always `event`. (enum: event) | 
**created_at** | **jiff::Timestamp** | The Unix timestamp, in seconds, when the event was created. | 
**r#type** | **Type** | The event type. Always `agent.session.async_action_requested`. (enum: agent.session.async_action_requested) | 
**data** | [**models::AgentSessionAsyncActionRequestedPayloadResource**](AgentSessionAsyncActionRequestedPayloadResource.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# BetaResponseWsError

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent** | Option<[**models::BetaAgentTag**](BetaAgentTag.md)> | The agent that owns this multi-agent streaming event. | [optional]
**r#type** | **Type** | The type of the event. Always `error`. (enum: error) | 
**status** | Option<**i64**> | The HTTP status code associated with a WebSocket protocol error. | [optional]
**sequence_number** | Option<**i64**> | The sequence number of an error emitted by the response stream. | [optional]
**error** | [**models::BetaResponseWsErrorError**](BetaResponseWsErrorError.md) |  | 
**stream_id** | Option<**String**> | The WebSocket lane that emitted this event. This field is present when the originating client event supplied a `stream_id`.  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



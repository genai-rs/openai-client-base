# BetaResponseContentPartBufferCreatedEvent

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | **Type** |  (enum: content_part_buffer.created) | 
**buffer_id** | **String** | The buffer identifier, scoped to this WebSocket connection and lane. | 
**stream_id** | Option<**String**> | The WebSocket lane. Omit this field to use the default lane. | [optional]
**content** | [**models::BetaContentPartBufferAudio**](BetaContentPartBufferAudio.md) |  | 
**expires_at** | **i64** | Unix timestamp in seconds when this unused buffer expires. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



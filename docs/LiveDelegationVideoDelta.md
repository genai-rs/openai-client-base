# LiveDelegationVideoDelta

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**event_id** | **String** | The unique ID of the Live server event. | 
**client_event_id** | Option<**String**> | The event_id of the client command associated with this server event, when supplied. | [optional]
**r#type** | **Type** | Defaults to `\"session.delegation.video.delta\"`. (enum: session.delegation.video.delta) | 
**delegation_id** | **String** | The client delegation ID. | 
**frame_index** | **i64** | Zero-based frame index in this delegation. | 
**offset_ms** | **i64** | Frame time in milliseconds on the media timeline. | 
**mime_type** | **String** | Image media type, image/jpeg or image/png. | 
**chunk_index** | **i64** | Zero-based chunk index within this frame. | 
**chunk_count** | **i64** | Total chunks in this frame. | 
**delta** | **String** | Chunk of the base64-encoded image. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# BetaVideoReadCall

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent** | Option<[**models::BetaAgentTag**](BetaAgentTag.md)> |  | [optional]
**r#type** | **Type** | Defaults to `\"video_read_call\"`. (enum: video_read_call) | 
**id** | **String** |  | 
**call_id** | **String** |  | 
**status** | [**models::BetaFunctionCallStatus**](BetaFunctionCallStatus.md) |  | 
**execution** | Option<[**models::BetaVideoExecution**](BetaVideoExecution.md)> |  | [optional]
**file_id** | Option<**String**> | The uploaded video file ID for a server read. | [optional]
**video_id** | Option<**String**> |  | [optional]
**start_seconds** | Option<**f64**> |  | [optional]
**end_seconds** | Option<**f64**> |  | [optional]
**compression** | Option<**f64**> |  | [optional]
**modalities** | Option<[**Vec<models::BetaVideoModality>**](BetaVideoModality.md)> |  | [optional]
**frames** | Option<[**models::BetaVideoFrameOptions**](BetaVideoFrameOptions.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# VideoReadCall

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | **Type** | Defaults to `\"video_read_call\"`. (enum: video_read_call) | 
**id** | **String** |  | 
**call_id** | **String** |  | 
**status** | [**models::FunctionCallStatus**](FunctionCallStatus.md) |  | 
**execution** | Option<[**models::VideoExecution**](VideoExecution.md)> |  | [optional]
**file_id** | Option<**String**> | The uploaded video file ID for a server read. | [optional]
**video_id** | Option<**String**> |  | [optional]
**start_seconds** | Option<**f64**> |  | [optional]
**end_seconds** | Option<**f64**> |  | [optional]
**compression** | Option<**f64**> |  | [optional]
**modalities** | Option<[**Vec<models::VideoModality>**](VideoModality.md)> |  | [optional]
**frames** | Option<[**models::VideoFrameOptions**](VideoFrameOptions.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



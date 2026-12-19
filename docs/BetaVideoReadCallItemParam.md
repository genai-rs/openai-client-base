# BetaVideoReadCallItemParam

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent** | Option<[**models::BetaAgentTagParam**](BetaAgentTagParam.md)> |  | [optional]
**call_id** | **String** |  | 
**r#type** | **Type** | Defaults to `\"video_read_call\"`. (enum: video_read_call) | 
**id** | **String** |  | 
**video_id** | Option<**String**> | The client video ID, 1 to 64 UTF-8 bytes. | [optional]
**file_id** | Option<**String**> | The uploaded video file ID for server execution, 1 to 64 UTF-8 bytes. | [optional]
**compression** | Option<**f64**> |  | [optional]
**frames** | Option<[**models::BetaVideoFrameOptionsParam**](BetaVideoFrameOptionsParam.md)> |  | [optional]
**status** | **Status** | Defaults to `\"completed\"`. (enum: completed) | 
**execution** | [**models::BetaVideoExecution**](BetaVideoExecution.md) |  | 
**start_seconds** | **f64** |  | 
**end_seconds** | **f64** |  | 
**modalities** | [**HashSet<models::BetaVideoModality>**](BetaVideoModality.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# BetaVideoReadCallOutputItemParam

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent** | Option<[**models::BetaAgentTagParam**](BetaAgentTagParam.md)> |  | [optional]
**call_id** | **String** |  | 
**r#type** | **Type** | Defaults to `\"video_read_call_output\"`. (enum: video_read_call_output) | 
**id** | Option<**String**> |  | [optional]
**execution** | [**models::BetaVideoExecution**](BetaVideoExecution.md) |  | 
**status** | **Status** | The tool finished processing the call and returned media or a diagnostic.  Defaults to `\"completed\"`. (enum: completed) | 
**output** | [**models::BetaVideoReadCallOutputItemParamOutput**](BetaVideoReadCallOutputItemParamOutput.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



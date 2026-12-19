# BetaResponseInjectEvent

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | **Type** | The event discriminator. Always `response.inject`. (enum: response.inject) | 
**response_id** | **String** | The ID of the active response that should receive the input. | 
**input** | [**Vec<models::BetaResponseInjectEventInputInner>**](BetaResponseInjectEventInputInner.md) | Input items to inject into the active response. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



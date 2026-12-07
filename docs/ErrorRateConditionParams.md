# ErrorRateConditionParams

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | **Type** | Defaults to `\"error_rate\"`. (enum: error_rate) | 
**threshold** | **f64** |  | 
**window_seconds** | **i64** | Evaluation window in seconds. Must be 300, 900, or 1800 (5, 15, or 30 minutes). | 
**status_class** | Option<[**models::ErrorStatusClass**](ErrorStatusClass.md)> |  | [optional]
**status_codes** | Option<**Vec<i64>**> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# RateLimitUtilizationMeasurement

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | **Type** | Defaults to `\"rate_limit_utilization\"`. (enum: rate_limit_utilization) | 
**value** | **f64** | Peak utilization of the enforced bucket in the evaluated minute. | 
**threshold** | **f64** |  | 
**metric** | [**models::RateLimitMetric**](RateLimitMetric.md) |  | 
**rate_limit_scope** | **String** | Enforced quota scope, which can be shared by multiple models. | 
**consecutive_minutes** | **i64** | Configured consecutive breaching minutes required to trigger. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



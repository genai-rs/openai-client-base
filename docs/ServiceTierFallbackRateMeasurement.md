# ServiceTierFallbackRateMeasurement

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | **Type** | Defaults to `\"service_tier_fallback_rate\"`. (enum: service_tier_fallback_rate) | 
**value** | **f64** | Fallback count divided by eligible attempt count. | 
**threshold** | **f64** |  | 
**source_tier** | [**models::FallbackSourceTier**](FallbackSourceTier.md) |  | 
**eligible_attempt_count** | **i64** | Eligible routing attempts in the evaluated window. | 
**fallback_count** | **i64** | Eligible attempts downgraded to standard due to capacity. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



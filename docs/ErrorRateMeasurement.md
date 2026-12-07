# ErrorRateMeasurement

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | **Type** | Defaults to `\"error_rate\"`. (enum: error_rate) | 
**value** | **f64** |  | 
**threshold** | **f64** |  | 
**request_count** | **i64** | All matching requests, including successes and other HTTP statuses. | 
**error_count** | **i64** | Requests with dimensions.http_status for per-status rules; all 5xx errors for legacy aggregate snapshots. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



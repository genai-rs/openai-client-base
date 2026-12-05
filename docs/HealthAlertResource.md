# HealthAlertResource

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  | 
**object** | [**models::HealthAlertObject**](HealthAlertObject.md) |  | 
**created_at** | **i64** | Initial notification persistence, in Unix seconds. | 
**r#type** | [**models::TransitionType**](TransitionType.md) |  | 
**alert_rule_id** | **String** |  | 
**occurred_at** | **i64** | Evaluated transition time, in Unix seconds. | 
**group_by** | Option<**Vec<String>**> | Present only on legacy notifications. | [optional]
**dimensions** | [**models::AlertDimensions**](AlertDimensions.md) |  | 
**window** | [**models::AlertWindow**](AlertWindow.md) |  | 
**measurement** | [**models::HealthAlertResourceMeasurement**](HealthAlertResourceMeasurement.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



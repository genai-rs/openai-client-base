# HealthAlertRuleResource

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  | 
**object** | **Object** | Defaults to `\"health.alert_rule\"`. (enum: health.alert_rule) | 
**organization_id** | **String** |  | 
**name** | **String** |  | 
**enabled** | **bool** |  | 
**condition** | [**models::HealthAlertRuleResourceCondition**](HealthAlertRuleResourceCondition.md) |  | 
**filters** | [**models::AlertRuleFilters**](AlertRuleFilters.md) |  | 
**notifications** | [**models::AlertRuleNotifications**](AlertRuleNotifications.md) |  | 
**version** | **i64** |  | 
**created_at** | **i64** |  | 
**updated_at** | **i64** |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



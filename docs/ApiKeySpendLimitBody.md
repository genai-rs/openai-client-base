# ApiKeySpendLimitBody

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**threshold_amount** | **i64** | The monthly hard spend limit amount, in USD cents. | 
**currency** | **Currency** | The currency for the threshold amount. Currently, only `USD` is supported.  Defaults to `\"USD\"`. (enum: USD) | 
**interval** | **Interval** | The time interval for evaluating spend against the threshold. Currently, only `month` is supported.  Defaults to `\"month\"`. (enum: month) | 
**enforcement** | [**models::ApiKeySpendLimitEnforcementBody**](ApiKeySpendLimitEnforcementBody.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# OutcomeEvaluationResource

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  | 
**session_id** | **String** |  | 
**outcome_id** | **String** |  | 
**turn_id** | **String** |  | 
**iteration** | **i64** |  | 
**status** | [**models::EvaluationStatusResource**](EvaluationStatusResource.md) |  | 
**usage** | Option<[**models::TokenUsageResource**](TokenUsageResource.md)> | Tokens used by this evaluation alone, or null when unavailable. | 
**verdict** | Option<[**models::VerdictResource**](VerdictResource.md)> |  | 
**feedback** | Option<**String**> |  | 
**error** | Option<[**models::EvaluationErrorResource**](EvaluationErrorResource.md)> |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



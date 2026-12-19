# SessionEventAgentSessionOutcomeEvaluationFailed

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | **Type** | The type of the object. Always `agent.session.outcome.evaluation.failed`.  Defaults to `\"agent.session.outcome.evaluation.failed\"`. (enum: agent.session.outcome.evaluation.failed) | 
**event_id** | **String** |  | 
**session_id** | **String** |  | 
**turn_id** | **String** |  | 
**evaluation** | [**models::OutcomeEvaluationResource**](OutcomeEvaluationResource.md) |  | 
**obfuscation** | Option<**String**> | Random alphanumeric padding. Present when stream obfuscation is enabled. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



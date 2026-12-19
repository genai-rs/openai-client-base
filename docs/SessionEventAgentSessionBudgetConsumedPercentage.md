# SessionEventAgentSessionBudgetConsumedPercentage

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | **Type** | The type of the object. Always `agent.session.budget_consumed_percentage`.  Defaults to `\"agent.session.budget_consumed_percentage\"`. (enum: agent.session.budget_consumed_percentage) | 
**event_id** | **String** | The unique event ID. Retries of this crossing retain the same ID. | 
**session_id** | **String** | The session whose spending crossed the threshold. | 
**threshold_percentage** | **i64** | The highest newly crossed integer percentage. Additional values may be enabled. | 
**spend_control** | [**models::SessionBudgetPercentageSpendControlResource**](SessionBudgetPercentageSpendControlResource.md) |  | 
**obfuscation** | Option<**String**> | Random alphanumeric padding. Present when stream obfuscation is enabled. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



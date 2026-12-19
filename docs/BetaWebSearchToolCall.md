# BetaWebSearchToolCall

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent** | Option<[**models::BetaAgentTag**](BetaAgentTag.md)> | The agent that produced this item. | [optional]
**id** | **String** | The unique ID of the web search tool call.  | 
**r#type** | **Type** | The type of the web search tool call. Always `web_search_call`.  (enum: web_search_call) | 
**status** | [**models::BetaWebSearchCallStatus**](BetaWebSearchCallStatus.md) |  | 
**action** | Option<[**models::BetaWebSearchToolCallAction**](BetaWebSearchToolCallAction.md)> |  | [optional]
**results** | Option<[**Vec<models::BetaWebSearchResult>**](BetaWebSearchResult.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



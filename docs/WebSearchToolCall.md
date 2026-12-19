# WebSearchToolCall

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** | The unique ID of the web search tool call.  | 
**r#type** | **Type** | The type of the web search tool call. Always `web_search_call`.  (enum: web_search_call) | 
**status** | [**models::WebSearchCallStatus**](WebSearchCallStatus.md) |  | 
**action** | Option<[**models::WebSearchToolCallAction**](WebSearchToolCallAction.md)> |  | [optional]
**results** | Option<[**Vec<models::WebSearchResult>**](WebSearchResult.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



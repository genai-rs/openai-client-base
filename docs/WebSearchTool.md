# WebSearchTool

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | **Type** | The type of the web search tool. One of `web_search` or `web_search_2025_08_26`.  Defaults to `\"web_search\"`. (enum: web_search, web_search_2025_08_26) | 
**external_web_access** | Option<**bool**> | Allow live internet access for web search. Defaults to true when omitted. When false, the web search tool runs in offline/cache-only mode and will not fetch new external content.  Defaults to `true`. | [optional]
**filters** | Option<[**models::WebSearchToolFilters**](WebSearchToolFilters.md)> |  | [optional]
**user_location** | Option<[**models::WebSearchApproximateLocation**](WebSearchApproximateLocation.md)> |  | [optional]
**search_context_size** | Option<**SearchContextSize**> | High level guidance for the amount of context window space to use for the search. One of `low`, `medium`, or `high`. `medium` is the default.  Defaults to `\"medium\"`. (enum: low, medium, high) | [optional]
**search_content_types** | Option<[**Vec<models::SearchContentType>**](SearchContentType.md)> | The content types to include in web search results. | [optional]
**image_settings** | Option<[**models::WebSearchImageSettingsParam**](WebSearchImageSettingsParam.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



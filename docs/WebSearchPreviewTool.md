# WebSearchPreviewTool

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | **Type** | The type of the web search tool. One of `web_search_preview` or `web_search_preview_2025_03_11`.  Defaults to `\"web_search_preview\"`. (enum: web_search_preview, web_search_preview_2025_03_11) | 
**user_location** | Option<[**models::ApproximateLocation**](ApproximateLocation.md)> |  | [optional]
**search_context_size** | Option<[**models::SearchContextSize**](SearchContextSize.md)> |  | [optional]
**search_content_types** | Option<[**Vec<models::SearchContentType>**](SearchContentType.md)> | Response only. Omit this field when using `web_search_preview` or `web_search_preview_2025_03_11`. To choose which content types to search, use `web_search`. | [optional][readonly]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



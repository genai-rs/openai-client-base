# BetaUrlCitationBody

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | **Type** | The type of the URL citation. Always `url_citation`.  Defaults to `\"url_citation\"`. (enum: url_citation) | 
**url** | **String** | The URL of the web resource. | 
**start_index** | **i64** | Where the citation starts in this part's `text`. Count Unicode code points from zero. | 
**end_index** | **i64** | The position immediately after the citation in this part's `text`. Count Unicode code points from zero. If the citation ends the part, `end_index` equals the length of `text` in code points. | 
**title** | **String** | The title of the web resource. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



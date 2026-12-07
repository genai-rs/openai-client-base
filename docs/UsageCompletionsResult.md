# UsageCompletionsResult

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**completion_window** | Option<[**models::CompletionWindow**](CompletionWindow.md)> |  | [optional]
**api_source** | Option<**ApiSource**> | When grouped by `api_source`, `agents_api` identifies attributed Agents API activity and `unlabeled` includes all records without published source attribution, including historical and unknown origins. Unlabeled does not imply direct API usage. Without source grouping, this field is null. (enum: agents_api, unlabeled) | [optional]
**object** | **Object** |  (enum: organization.usage.completions.result) | 
**input_tokens** | **i64** | The aggregated number of input tokens used, including cached and cache-write tokens. This includes text, audio, and image tokens. For customers subscribed to Scale Tier, this includes Scale Tier tokens. | 
**input_cached_tokens** | Option<**i64**> | The aggregated number of cached input tokens used across text, audio, and image inputs. For customers subscribed to Scale Tier, this includes Scale Tier tokens. | [optional]
**input_cache_write_tokens** | Option<**i64**> | The aggregated number of input tokens written to the cache across 30-minute and 12-hour retention periods. | [optional]
**input_cache_write_30m_tokens** | Option<**i64**> | The aggregated number of input tokens written to the cache with a 30-minute retention period. May be absent or null for older responses. | [optional]
**input_cache_write_12h_tokens** | Option<**i64**> | The aggregated number of input tokens written to the cache with a 12-hour retention period. | [optional]
**input_uncached_tokens** | Option<**i64**> | The aggregated number of uncached input tokens used across text, audio, and image inputs, excluding cache-write tokens. | [optional]
**output_tokens** | **i64** | The aggregated number of output tokens used across text, audio, and image outputs. For customers subscribed to Scale Tier, this includes Scale Tier tokens. | 
**input_text_tokens** | Option<**i64**> | The aggregated number of uncached text input tokens used, excluding cache-write tokens. | [optional]
**output_text_tokens** | Option<**i64**> | The aggregated number of text output tokens used. | [optional]
**input_cached_text_tokens** | Option<**i64**> | The aggregated number of cached text input tokens used. | [optional]
**input_audio_tokens** | Option<**i64**> | The aggregated number of uncached audio input tokens used. | [optional]
**input_cached_audio_tokens** | Option<**i64**> | The aggregated number of cached audio input tokens used. | [optional]
**output_audio_tokens** | Option<**i64**> | The aggregated number of audio output tokens used. | [optional]
**input_image_tokens** | Option<**i64**> | The aggregated number of uncached image input tokens used. | [optional]
**input_cached_image_tokens** | Option<**i64**> | The aggregated number of cached image input tokens used. | [optional]
**output_image_tokens** | Option<**i64**> | The aggregated number of image output tokens used. | [optional]
**num_model_requests** | **i64** | The count of requests made to the model. | 
**project_id** | Option<**String**> | When `group_by=project_id`, this field provides the project ID of the grouped usage result. | [optional]
**user_id** | Option<**String**> | When `group_by=user_id`, this field provides the user ID of the grouped usage result. | [optional]
**api_key_id** | Option<**String**> | When `group_by=api_key_id`, this field provides the API key ID of the grouped usage result. | [optional]
**model** | Option<**String**> | ID of the model to use | [optional]
**batch** | Option<**bool**> | When `group_by=batch`, this field tells whether the grouped usage result is batch or not. | [optional]
**service_tier** | Option<**String**> | When `group_by=service_tier`, this field provides the service tier of the grouped usage result. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



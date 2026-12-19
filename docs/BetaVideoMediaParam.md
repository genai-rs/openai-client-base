# BetaVideoMediaParam

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**frames** | Option<[**Vec<models::BetaVideoFrameParam>**](BetaVideoFrameParam.md)> | Frames in strictly increasing timestamp order. For a client read, supply at least one frame if frames were requested. For a server read, replay the returned media unchanged. The requested interval may contain only audio or only frames, even when both were requested. | [optional]
**audio** | Option<[**models::BetaVideoAudioParam**](BetaVideoAudioParam.md)> |  | [optional]
**prompt_cache_breakpoint** | Option<[**models::BetaPromptCacheBreakpointParam**](BetaPromptCacheBreakpointParam.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



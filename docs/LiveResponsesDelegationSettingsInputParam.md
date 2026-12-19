# LiveResponsesDelegationSettingsInputParam

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**model** | **String** | The model used for server-owned Responses delegations. | 
**instructions** | Option<**String**> | Instructions for the delegated Responses model, separate from Live instructions. See [backend prompting](https://developers.openai.com/api/docs/guides/live-delegation#start-with-your-existing-backend-prompt). | [optional]
**max_output_tokens** | Option<**i64**> | Maximum number of output tokens for each delegated response. | [optional]
**service_tier** | Option<[**models::LiveResponsesServiceTier**](LiveResponsesServiceTier.md)> |  | [optional]
**reasoning** | Option<[**models::LiveDelegationReasoningInputParam**](LiveDelegationReasoningInputParam.md)> |  | [optional]
**text** | Option<[**models::LiveDelegationTextInputParam**](LiveDelegationTextInputParam.md)> |  | [optional]
**tools** | Option<[**Vec<models::LiveResponsesDelegationSettingsInputParamToolsInner>**](LiveResponsesDelegationSettingsInputParamToolsInner.md)> | Tools available to the Responses backend while it handles tasks delegated by the Live model. | [optional]
**tool_choice** | Option<[**models::LiveResponsesDelegationSettingsInputParamToolChoice**](LiveResponsesDelegationSettingsInputParamToolChoice.md)> |  | [optional]
**parallel_tool_calls** | Option<**bool**> | Whether the delegated Responses model may request multiple tool calls in a single response. | [optional]
**include_input_audio** | Option<**bool**> | Whether to include audio from the most recent user turn alongside the transcript in each delegated request. Requires a Responses model that supports audio input. Set only at session creation. Defaults to false. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# CreateTranscriptionResponseJson

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**text** | **String** | The transcribed text. | 
**languages** | Option<[**Vec<models::TranscriptionLanguage>**](TranscriptionLanguage.md)> | The languages detected in the audio. Returned by `gpt-transcribe`. An empty array indicates that no language could be reliably detected.  | [optional]
**logprobs** | Option<[**Vec<models::CreateTranscriptionResponseJsonLogprobsInner>**](CreateTranscriptionResponseJsonLogprobsInner.md)> | Token log probabilities for the transcription. Returned when `include` contains `logprobs` with `response_format=json` on `gpt-transcribe` or a supported legacy transcription model.  | [optional]
**usage** | Option<[**models::CreateTranscriptionResponseJsonUsage**](CreateTranscriptionResponseJsonUsage.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



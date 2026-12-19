# RealtimeSessionCreateResponseGaAudioInput

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**format** | Option<[**models::RealtimeAudioFormats**](RealtimeAudioFormats.md)> |  | [optional]
**transcription** | Option<[**models::AudioTranscriptionResponse**](AudioTranscriptionResponse.md)> | Optional input transcription runs separately from the voice model. The transcript may differ from what the model heard. Set this field to `null` to turn transcription off. See [Realtime transcription](https://developers.openai.com/api/docs/guides/realtime-transcription) for model and language options.  | [optional]
**noise_reduction** | Option<[**models::RealtimeSessionCreateResponseGaAudioInputNoiseReduction**](RealtimeSessionCreateResponseGaAudioInputNoiseReduction.md)> |  | [optional]
**turn_detection** | Option<[**models::RealtimeTurnDetection**](RealtimeTurnDetection.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



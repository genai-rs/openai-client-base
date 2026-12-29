# LiveInitialSessionAudioOutputParam

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**voice** | Option<**String**> | The voice used for Live speech, as a built-in voice name or a custom voice object containing its ID. Defaults to `marin` and cannot change after startup. | [optional]
**gain_db** | Option<**f64**> | Gain applied to the mixed output before recording and encoding, from -12 to +12 dB. Defaults to 0 dB (unchanged). Negative values lower the volume. Positive values raise it, subject to peak limiting. Cannot change after startup. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



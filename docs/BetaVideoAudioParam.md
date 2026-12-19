# BetaVideoAudioParam

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start_seconds** | **f64** | The recording's start time in source seconds. For a client-executed read, match the requested start. A server read may start at the first available sample. | 
**audio_url** | **String** | For a client read, supply one WAV or M4A recording at least 12.5 milliseconds long as an inline base64 data URL. When replaying a server read, pass back the original `audio/pcm` data URL unchanged. It contains mono 24 kHz PCM16 audio. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



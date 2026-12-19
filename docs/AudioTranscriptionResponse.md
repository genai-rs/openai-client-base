# AudioTranscriptionResponse

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**model** | Option<**String**> | Use `gpt-live-transcribe` for [live transcription](https://developers.openai.com/api/docs/guides/realtime-transcription). This model does not support voice activity detection (VAD). To update a transcription session over WebSocket, send `session.update` with `session.type` set to `transcription`. Set `session.audio.input.transcription` to the model and language configuration and `session.audio.input.turn_detection` to `null`. If you omit `turn_detection`, models that support VAD keep the current setting. Switching to `gpt-live-transcribe` disables VAD even when you omit the field. Use `gpt-transcribe` for committed audio over WebSocket. The legacy Whisper 1 and GPT-4o transcription models are scheduled to shut down on February 26, 2027.  | [optional]
**language** | Option<**String**> | The language of the input audio.  | [optional]
**languages** | Option<**Vec<String>**> | The possible input audio languages configured for transcription, in [ISO-639-1](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes) format.  | [optional]
**keywords** | Option<**Vec<String>**> | Words or phrases configured to guide transcription of the input audio.  | [optional]
**prompt** | Option<**String**> | The prompt configured for input audio transcription, when present.  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



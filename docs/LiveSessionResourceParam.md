# LiveSessionResourceParam

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**model** | [**models::ModelIdsLive**](ModelIdsLive.md) |  | 
**safety_identifier** | Option<**String**> | A stable identifier for your end user, used for safety monitoring and abuse detection. | [optional]
**instructions** | Option<**String**> | Frontend instructions for voice, conversation, interruptions, and when to delegate. Start with the [Live prompting guide](https://developers.openai.com/api/docs/guides/live-prompting); put business rules and tool workflows in a separate [backend prompt](https://developers.openai.com/api/docs/guides/live-delegation#start-with-your-existing-backend-prompt). Limited to 16,384 client-supplied tokens. Omitted or blank instructions use server defaults. Immutable after startup. | [optional]
**speech_eagerness** | [**models::LiveSpeechEagerness**](LiveSpeechEagerness.md) |  | 
**input** | Option<[**Vec<models::LiveInitialItem>**](LiveInitialItem.md)> | Ordered text-only history supplied before startup. Supports developer, user, and assistant messages with one text part each; at most 128 messages and a configured rendered-token limit (8,192 by default). | [optional]
**audio** | Option<[**models::LiveInitialSessionAudioParam**](LiveInitialSessionAudioParam.md)> |  | [optional]
**delegation** | Option<[**models::LiveSessionResourceParamDelegation**](LiveSessionResourceParamDelegation.md)> |  | [optional]
**triggers** | Option<[**Vec<models::LiveDecisionTriggerInputParam>**](LiveDecisionTriggerInputParam.md)> | At most one Decisions trigger per transcript event type. Triggers run independently of delegation. On update, omit triggers to keep the current configuration, send a list to replace it, or send an empty list to disable triggers. | [optional]
**store** | Option<**bool**> | Whether to store the session for later forking and recording download. Defaults to false for new sessions. | [optional]
**client** | Option<[**models::LiveClientConfigParam**](LiveClientConfigParam.md)> |  | [optional]
**id** | **String** | The unique ID of the Live session. Use this ID for sideband connections, forking, and recording download. | 
**expires_at** | **i64** | The Unix timestamp, in seconds, at which the Live session expires. | 
**status** | **Status** | The status of the session snapshot. Always `active`, including the final snapshot in session.closed; use the event type to determine that the session has closed.  Defaults to `\"active\"`. (enum: active) | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



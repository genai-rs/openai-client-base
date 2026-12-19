# CreateConversationBody

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metadata** | Option<**std::collections::HashMap<String, String>**> | Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format.  Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.  | [optional]
**safety_identifier** | Option<**String**> | A stable identifier used for safety monitoring and abuse detection. | [optional]
**items** | Option<[**Vec<models::ConversationInputItem>**](ConversationInputItem.md)> | Initial items to include in the conversation context. You may add up to 20 items at a time. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# CreateConversationItemsRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**Vec<models::ConversationInputItem>**](ConversationInputItem.md) | The items to add to the conversation. You may add up to 20 items at a time. Function and custom tool outputs cannot include audio here. To save a tool result with audio, pass the conversation ID to `POST /v1/responses`.  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



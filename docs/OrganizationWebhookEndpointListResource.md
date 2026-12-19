# OrganizationWebhookEndpointListResource

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object** | **Object** | The object type, which is always list.  Defaults to `\"list\"`. (enum: list) | 
**data** | [**Vec<models::OrganizationWebhookEndpointBody>**](OrganizationWebhookEndpointBody.md) | The webhook endpoints in this page. | 
**first_id** | Option<**String**> | The ID of the first endpoint in this page. | 
**last_id** | Option<**String**> | The ID of the last endpoint in this page. | 
**has_more** | **bool** | Whether more webhook endpoints are available. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



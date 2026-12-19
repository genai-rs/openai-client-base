# PublicOrganizationCostResultModel

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**completion_window** | Option<[**models::ReportedCompletionWindow**](ReportedCompletionWindow.md)> |  | [optional]
**api_source** | Option<**String**> | API source (agents_api or unlabeled) when grouped by api_source; otherwise null. Unlabeled includes records without published source attribution. | [optional]
**object** | **Object** | Defaults to `\"organization.costs.result\"`. (enum: organization.costs.result) | 
**amount** | [**models::OrganizationCostAmountModel**](OrganizationCostAmountModel.md) |  | 
**line_item** | Option<**String**> |  | 
**list_amount** | Option<[**models::OrganizationCostAmountModel**](OrganizationCostAmountModel.md)> |  | [optional]
**model** | Option<**String**> | ID of the model to use | [optional]
**token_type** | Option<**String**> | The billed token category: `input`, `output`, `input_cached`, `input_cache_write_30m`, `input_cache_write_12h`, or `total`. For inference charges, `input` excludes separately billed cache reads and writes. For Scale Tier purchases, these categories describe purchased capacity. Null when line_item is null or when the category is unknown or inapplicable. Additional values may be introduced in the future. | [optional]
**model_family** | Option<**String**> | Billing reporting-family label when grouped by model_family. Null for charges without a mapping, or when not grouped by family, even if filtered. New labels may be added, and some labels describe non-model charges. | [optional]
**project_id** | Option<**String**> |  | 
**user_id** | Option<**String**> |  | [optional]
**api_key_id** | Option<**String**> |  | [optional]
**quantity** | Option<**f64**> |  | [optional]
**quantity_unit** | Option<[**models::OrganizationCostQuantityUnit**](OrganizationCostQuantityUnit.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# \ModelsApi

All URIs are relative to *https://api.openai.com/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_model**](ModelsApi.md#delete_model) | **DELETE** /models/{model} | Delete a fine-tuned model
[**list_models**](ModelsApi.md#list_models) | **GET** /models | List models
[**retrieve_model**](ModelsApi.md#retrieve_model) | **GET** /models/{model} | Retrieve model



## delete_model

> models::DeleteModelResponse delete_model(model, options)
Delete a fine-tuned model

Delete a fine-tuned model. You must have the Owner role in your organization to delete a model.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**model** | **String** | The model to delete | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
delete_model().configuration(&configuration).model(..).options(&options).call().await
```

### Return type

[**models::DeleteModelResponse**](DeleteModelResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_models

> models::ListModelsResponse list_models(limit, order, after, options)
List models

Lists the models available to your organization.  When pagination is enabled, the response includes `first_id`, `last_id`, and `has_more`. When pagination is disabled, the full list is returned with only `object` and `data`, and valid paging parameters are ignored. 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**limit** | Option<**i64**> | Maximum number of models to return. Defaults to 10,000.  Defaults to `10000`. |  |[default to 10000]
**order** | Option<**String**> | Sort by creation time. Use `desc` for newest first (the default) or `asc` for oldest first. Exact ties are ordered by model ID in the same direction. Keep the same order when continuing.  Defaults to `\"desc\"`. |  |[default to desc]
**after** | Option<**String**> | Pass the previous page's last_id to continue when has_more is true. Each request uses the current catalog and permissions. If the model is no longer visible, the request returns a 400 error. Omit after to restart from the beginning.  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
list_models().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::ListModelsResponse**](ListModelsResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieve_model

> models::Model retrieve_model(model, options)
Retrieve model

Retrieves a model instance, providing basic information about the model such as the owner and permissioning.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**model** | **String** | The ID of the model to use for this request | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieve_model().configuration(&configuration).model(..).options(&options).call().await
```

### Return type

[**models::Model**](Model.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


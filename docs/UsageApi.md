# \UsageApi

All URIs are relative to *https://api.openai.com/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**usage_audio_speeches**](UsageApi.md#usage_audio_speeches) | **GET** /organization/usage/audio_speeches | Audio speeches
[**usage_audio_transcriptions**](UsageApi.md#usage_audio_transcriptions) | **GET** /organization/usage/audio_transcriptions | Audio transcriptions
[**usage_code_interpreter_sessions**](UsageApi.md#usage_code_interpreter_sessions) | **GET** /organization/usage/code_interpreter_sessions | Code interpreter sessions
[**usage_completions**](UsageApi.md#usage_completions) | **GET** /organization/usage/completions | Completions
[**usage_costs**](UsageApi.md#usage_costs) | **GET** /organization/costs | Costs
[**usage_embeddings**](UsageApi.md#usage_embeddings) | **GET** /organization/usage/embeddings | Embeddings
[**usage_file_search_calls**](UsageApi.md#usage_file_search_calls) | **GET** /organization/usage/file_search_calls | File search calls
[**usage_images**](UsageApi.md#usage_images) | **GET** /organization/usage/images | Images
[**usage_moderations**](UsageApi.md#usage_moderations) | **GET** /organization/usage/moderations | Moderations
[**usage_vector_stores**](UsageApi.md#usage_vector_stores) | **GET** /organization/usage/vector_stores | Vector stores
[**usage_web_search_calls**](UsageApi.md#usage_web_search_calls) | **GET** /organization/usage/web_search_calls | Web search calls



## usage_audio_speeches

> models::UsageResponse usage_audio_speeches(start_time, end_time, bucket_width, project_ids, user_ids, api_key_ids, models, group_by, limit, page, options)
Audio speeches

Get audio speeches usage details for the organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**start_time** | **i64** | Start time (Unix seconds) of the query time range, inclusive. | [required] |
**end_time** | Option<**i64**> | End time (Unix seconds) of the query time range, exclusive. |  |
**bucket_width** | Option<**String**> | Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.  Defaults to `\"1d\"`. |  |[default to 1d]
**project_ids** | Option<**Vec<String>**> | Return only usage for these projects. |  |
**user_ids** | Option<**Vec<String>**> | Return only usage for these users. |  |
**api_key_ids** | Option<**Vec<String>**> | Return only usage for these API keys. |  |
**models** | Option<**Vec<String>**> | Return only usage for these models. |  |
**group_by** | Option<**Vec<String>**> | Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them. |  |
**limit** | Option<**i64**> | Specifies the number of buckets to return. - `bucket_width=1d`: default: 7, max: 31 - `bucket_width=1h`: default: 24, max: 168 - `bucket_width=1m`: default: 60, max: 1440  |  |
**page** | Option<**String**> | A cursor for use in pagination. Corresponding to the `next_page` field from the previous response. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
usage_audio_speeches().configuration(&configuration).start_time(..).options(&options).call().await
```

### Return type

[**models::UsageResponse**](UsageResponse.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## usage_audio_transcriptions

> models::UsageResponse usage_audio_transcriptions(start_time, end_time, bucket_width, project_ids, user_ids, api_key_ids, models, group_by, limit, page, options)
Audio transcriptions

Get audio transcriptions usage details for the organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**start_time** | **i64** | Start time (Unix seconds) of the query time range, inclusive. | [required] |
**end_time** | Option<**i64**> | End time (Unix seconds) of the query time range, exclusive. |  |
**bucket_width** | Option<**String**> | Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.  Defaults to `\"1d\"`. |  |[default to 1d]
**project_ids** | Option<**Vec<String>**> | Return only usage for these projects. |  |
**user_ids** | Option<**Vec<String>**> | Return only usage for these users. |  |
**api_key_ids** | Option<**Vec<String>**> | Return only usage for these API keys. |  |
**models** | Option<**Vec<String>**> | Return only usage for these models. |  |
**group_by** | Option<**Vec<String>**> | Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them. |  |
**limit** | Option<**i64**> | Specifies the number of buckets to return. - `bucket_width=1d`: default: 7, max: 31 - `bucket_width=1h`: default: 24, max: 168 - `bucket_width=1m`: default: 60, max: 1440  |  |
**page** | Option<**String**> | A cursor for use in pagination. Corresponding to the `next_page` field from the previous response. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
usage_audio_transcriptions().configuration(&configuration).start_time(..).options(&options).call().await
```

### Return type

[**models::UsageResponse**](UsageResponse.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## usage_code_interpreter_sessions

> models::UsageResponse usage_code_interpreter_sessions(start_time, end_time, bucket_width, project_ids, group_by, limit, page, options)
Code interpreter sessions

Get code interpreter sessions usage details for the organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**start_time** | **i64** | Start time (Unix seconds) of the query time range, inclusive. | [required] |
**end_time** | Option<**i64**> | End time (Unix seconds) of the query time range, exclusive. |  |
**bucket_width** | Option<**String**> | Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.  Defaults to `\"1d\"`. |  |[default to 1d]
**project_ids** | Option<**Vec<String>**> | Return only usage for these projects. |  |
**group_by** | Option<**Vec<String>**> | Group the usage data by the specified fields. Support fields include `project_id`. |  |
**limit** | Option<**i64**> | Specifies the number of buckets to return. - `bucket_width=1d`: default: 7, max: 31 - `bucket_width=1h`: default: 24, max: 168 - `bucket_width=1m`: default: 60, max: 1440  |  |
**page** | Option<**String**> | A cursor for use in pagination. Corresponding to the `next_page` field from the previous response. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
usage_code_interpreter_sessions().configuration(&configuration).start_time(..).options(&options).call().await
```

### Return type

[**models::UsageResponse**](UsageResponse.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## usage_completions

> models::UsageResponse usage_completions(start_time, end_time, bucket_width, project_ids, user_ids, api_key_ids, models, batch, api_source, group_by, limit, page, options)
Completions

Get completions usage details for the organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**start_time** | **i64** | Start time (Unix seconds) of the query time range, inclusive. | [required] |
**end_time** | Option<**i64**> | End time (Unix seconds) of the query time range, exclusive. |  |
**bucket_width** | Option<**String**> | Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.  Defaults to `\"1d\"`. |  |[default to 1d]
**project_ids** | Option<**Vec<String>**> | Return only usage for these projects. |  |
**user_ids** | Option<**Vec<String>**> | Return only usage for these users. |  |
**api_key_ids** | Option<**Vec<String>**> | Return only usage for these API keys. |  |
**models** | Option<**Vec<String>**> | Return only usage for these models. |  |
**batch** | Option<**bool**> | If `true`, return batch jobs only. If `false`, return non-batch jobs only. By default, return both.  |  |
**api_source** | Option<[**PublicUsageApiSource**](PublicUsageApiSource.md)> | Filter by product attribution. agents_api selects activity attributed to Agents; unlabeled selects all other activity this endpoint reports, including missing or unknown attribution. Unlabeled does not necessarily mean Direct API usage. Omit to include all eligible sources. |  |
**group_by** | Option<**Vec<String>**> | Group the usage data by the specified fields. Supported fields include `project_id`, `user_id`, `api_key_id`, `model`, `batch`, `service_tier`, `api_source`, `completion_window` or any combination of them. When grouped by `api_source`, results use `agents_api` for attributed Agents API activity and `unlabeled` for all other activity. Without source grouping, `api_source` is null. When grouped by `completion_window`, results use `2h`, `8h`, or `unlabeled` when no known or applicable window is available. Without window grouping, `completion_window` is null. Unlabeled does not imply Standard traffic. The field may be omitted when completion-window reporting is unavailable. Completion window is separate from `service_tier`; Batch's 24h window and legacy Flex scheduling are not included. Keep the same grouping and filters when following `next_page`. |  |
**limit** | Option<**i64**> | Specifies the number of buckets to return. - `bucket_width=1d`: default: 7, max: 31 - `bucket_width=1h`: default: 24, max: 168 - `bucket_width=1m`: default: 60, max: 1440  |  |
**page** | Option<**String**> | A cursor for use in pagination. Corresponding to the `next_page` field from the previous response. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
usage_completions().configuration(&configuration).start_time(..).options(&options).call().await
```

### Return type

[**models::UsageResponse**](UsageResponse.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## usage_costs

> models::PublicOrganizationCostsResource usage_costs(start_time, end_time, bucket_width, project_ids, api_key_ids, line_items, group_by, model_families, api_source, limit, page, options)
Costs

Get costs details for the organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**start_time** | **i64** | Start time (Unix seconds) of the query time range, inclusive. | [required] |
**end_time** | Option<**i64**> | End time (Unix seconds) of the query time range, exclusive. |  |
**bucket_width** | Option<**String**> | Width of each time bucket in response. Currently only `1d` is supported, default to `1d`.  Defaults to `\"1d\"`. |  |[default to 1d]
**project_ids** | Option<**Vec<String>**> | Return only costs for these projects. |  |
**api_key_ids** | Option<**Vec<String>**> | Return only costs for these API keys. |  |
**line_items** | Option<**Vec<String>**> | Return only costs for these exact line item names. Each value must match the complete `line_item` value, for example `gpt-6.3-astra, input_tokens`. |  |
**group_by** | Option<**Vec<String>**> | Group the costs by the specified fields. Supported fields include `project_id`, `user_id`, `line_item`, `api_key_id`, `model_family`, `api_source`, and `completion_window`. Support for combining `user_id` with `project_id` grouping or the `project_ids` filter depends on the organization and requested time range. Unsupported combinations return HTTP 400. When grouped by `api_source`, results use `agents_api` for attributed Agents API activity and `unlabeled` for all other activity. Without source grouping, `api_source` is null. When grouped by `model_family`, results include the billing reporting-family label. Charges without a mapping remain in the null family group so totals still reconcile. Without family grouping, `model_family` is null, including when a family filter is used. Family names may be added over time; clients should accept names they do not recognize. When grouped by `completion_window`, results use `2h`, `8h`, or `unlabeled` when no known or applicable window is available. Without window grouping, `completion_window` is null. Unlabeled does not imply Standard traffic. The field may be omitted when completion-window reporting is unavailable. Batch's 24h window and legacy Flex scheduling are not included. Existing line item names and exact-name filters are unchanged. Keep the same grouping and filters when following `next_page`. |  |
**model_families** | Option<[**UsageCostsModelFamiliesParameter**](UsageCostsModelFamiliesParameter.md)> | Filter by exact billing reporting-family names. Pass one name or repeat model_families[] for multiple names; any listed name may match, and other filters still apply. Unknown nonempty names match no records. Omit for all families. Empty strings, empty arrays, and empty array entries are invalid. Wildcards, aliases, and a selector for the null family are not supported. |  |
**api_source** | Option<[**PublicUsageApiSource**](PublicUsageApiSource.md)> | Filter by product attribution. agents_api selects activity attributed to Agents; unlabeled selects all other activity this endpoint reports, including missing or unknown attribution. Unlabeled does not necessarily mean Direct API usage. Omit to include all eligible sources. |  |
**limit** | Option<**i64**> | A limit on the number of buckets to be returned. Limit can range between 1 and 180, and the default is 7.  Defaults to `7`. |  |[default to 7]
**page** | Option<**String**> | A cursor for use in pagination. Corresponding to the `next_page` field from the previous response. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
usage_costs().configuration(&configuration).start_time(..).options(&options).call().await
```

### Return type

[**models::PublicOrganizationCostsResource**](PublicOrganizationCostsResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## usage_embeddings

> models::UsageResponse usage_embeddings(start_time, end_time, bucket_width, project_ids, user_ids, api_key_ids, models, group_by, limit, page, options)
Embeddings

Get embeddings usage details for the organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**start_time** | **i64** | Start time (Unix seconds) of the query time range, inclusive. | [required] |
**end_time** | Option<**i64**> | End time (Unix seconds) of the query time range, exclusive. |  |
**bucket_width** | Option<**String**> | Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.  Defaults to `\"1d\"`. |  |[default to 1d]
**project_ids** | Option<**Vec<String>**> | Return only usage for these projects. |  |
**user_ids** | Option<**Vec<String>**> | Return only usage for these users. |  |
**api_key_ids** | Option<**Vec<String>**> | Return only usage for these API keys. |  |
**models** | Option<**Vec<String>**> | Return only usage for these models. |  |
**group_by** | Option<**Vec<String>**> | Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them. |  |
**limit** | Option<**i64**> | Specifies the number of buckets to return. - `bucket_width=1d`: default: 7, max: 31 - `bucket_width=1h`: default: 24, max: 168 - `bucket_width=1m`: default: 60, max: 1440  |  |
**page** | Option<**String**> | A cursor for use in pagination. Corresponding to the `next_page` field from the previous response. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
usage_embeddings().configuration(&configuration).start_time(..).options(&options).call().await
```

### Return type

[**models::UsageResponse**](UsageResponse.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## usage_file_search_calls

> models::UsageResponse usage_file_search_calls(start_time, end_time, bucket_width, project_ids, user_ids, api_key_ids, vector_store_ids, group_by, limit, page, options)
File search calls

Get file search calls usage details for the organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**start_time** | **i64** | Start time (Unix seconds) of the query time range, inclusive. | [required] |
**end_time** | Option<**i64**> | End time (Unix seconds) of the query time range, exclusive. |  |
**bucket_width** | Option<**String**> | Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.  Defaults to `\"1d\"`. |  |[default to 1d]
**project_ids** | Option<**Vec<String>**> | Return only usage for these projects. |  |
**user_ids** | Option<**Vec<String>**> | Return only usage for these users. |  |
**api_key_ids** | Option<**Vec<String>**> | Return only usage for these API keys. |  |
**vector_store_ids** | Option<**Vec<String>**> | Return only usage for these vector stores. |  |
**group_by** | Option<**Vec<String>**> | Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `vector_store_id` or any combination of them. |  |
**limit** | Option<**i64**> | Specifies the number of buckets to return. - `bucket_width=1d`: default: 7, max: 31 - `bucket_width=1h`: default: 24, max: 168 - `bucket_width=1m`: default: 60, max: 1440  |  |
**page** | Option<**String**> | A cursor for use in pagination. Corresponding to the `next_page` field from the previous response. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
usage_file_search_calls().configuration(&configuration).start_time(..).options(&options).call().await
```

### Return type

[**models::UsageResponse**](UsageResponse.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## usage_images

> models::UsageResponse usage_images(start_time, end_time, bucket_width, sources, sizes, project_ids, user_ids, api_key_ids, models, group_by, limit, page, options)
Images

Get images usage details for the organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**start_time** | **i64** | Start time (Unix seconds) of the query time range, inclusive. | [required] |
**end_time** | Option<**i64**> | End time (Unix seconds) of the query time range, exclusive. |  |
**bucket_width** | Option<**String**> | Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.  Defaults to `\"1d\"`. |  |[default to 1d]
**sources** | Option<**Vec<String>**> | Return only usages for these sources. Possible values are `image.generation`, `image.edit`, `image.variation` or any combination of them. |  |
**sizes** | Option<**Vec<String>**> | Return only usages for these image sizes. Possible values are `256x256`, `512x512`, `1024x1024`, `1792x1792`, `1024x1792` or any combination of them. |  |
**project_ids** | Option<**Vec<String>**> | Return only usage for these projects. |  |
**user_ids** | Option<**Vec<String>**> | Return only usage for these users. |  |
**api_key_ids** | Option<**Vec<String>**> | Return only usage for these API keys. |  |
**models** | Option<**Vec<String>**> | Return only usage for these models. |  |
**group_by** | Option<**Vec<String>**> | Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model`, `size`, `source` or any combination of them. |  |
**limit** | Option<**i64**> | Specifies the number of buckets to return. - `bucket_width=1d`: default: 7, max: 31 - `bucket_width=1h`: default: 24, max: 168 - `bucket_width=1m`: default: 60, max: 1440  |  |
**page** | Option<**String**> | A cursor for use in pagination. Corresponding to the `next_page` field from the previous response. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
usage_images().configuration(&configuration).start_time(..).options(&options).call().await
```

### Return type

[**models::UsageResponse**](UsageResponse.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## usage_moderations

> models::UsageResponse usage_moderations(start_time, end_time, bucket_width, project_ids, user_ids, api_key_ids, models, group_by, limit, page, options)
Moderations

Get moderations usage details for the organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**start_time** | **i64** | Start time (Unix seconds) of the query time range, inclusive. | [required] |
**end_time** | Option<**i64**> | End time (Unix seconds) of the query time range, exclusive. |  |
**bucket_width** | Option<**String**> | Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.  Defaults to `\"1d\"`. |  |[default to 1d]
**project_ids** | Option<**Vec<String>**> | Return only usage for these projects. |  |
**user_ids** | Option<**Vec<String>**> | Return only usage for these users. |  |
**api_key_ids** | Option<**Vec<String>**> | Return only usage for these API keys. |  |
**models** | Option<**Vec<String>**> | Return only usage for these models. |  |
**group_by** | Option<**Vec<String>**> | Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them. |  |
**limit** | Option<**i64**> | Specifies the number of buckets to return. - `bucket_width=1d`: default: 7, max: 31 - `bucket_width=1h`: default: 24, max: 168 - `bucket_width=1m`: default: 60, max: 1440  |  |
**page** | Option<**String**> | A cursor for use in pagination. Corresponding to the `next_page` field from the previous response. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
usage_moderations().configuration(&configuration).start_time(..).options(&options).call().await
```

### Return type

[**models::UsageResponse**](UsageResponse.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## usage_vector_stores

> models::UsageResponse usage_vector_stores(start_time, end_time, bucket_width, project_ids, group_by, limit, page, options)
Vector stores

Get vector stores usage details for the organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**start_time** | **i64** | Start time (Unix seconds) of the query time range, inclusive. | [required] |
**end_time** | Option<**i64**> | End time (Unix seconds) of the query time range, exclusive. |  |
**bucket_width** | Option<**String**> | Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.  Defaults to `\"1d\"`. |  |[default to 1d]
**project_ids** | Option<**Vec<String>**> | Return only usage for these projects. |  |
**group_by** | Option<**Vec<String>**> | Group the usage data by the specified fields. Support fields include `project_id`. |  |
**limit** | Option<**i64**> | Specifies the number of buckets to return. - `bucket_width=1d`: default: 7, max: 31 - `bucket_width=1h`: default: 24, max: 168 - `bucket_width=1m`: default: 60, max: 1440  |  |
**page** | Option<**String**> | A cursor for use in pagination. Corresponding to the `next_page` field from the previous response. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
usage_vector_stores().configuration(&configuration).start_time(..).options(&options).call().await
```

### Return type

[**models::UsageResponse**](UsageResponse.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## usage_web_search_calls

> models::UsageResponse usage_web_search_calls(start_time, end_time, bucket_width, project_ids, user_ids, api_key_ids, models, context_levels, group_by, limit, page, options)
Web search calls

Get web search calls usage details for the organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**start_time** | **i64** | Start time (Unix seconds) of the query time range, inclusive. | [required] |
**end_time** | Option<**i64**> | End time (Unix seconds) of the query time range, exclusive. |  |
**bucket_width** | Option<**String**> | Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.  Defaults to `\"1d\"`. |  |[default to 1d]
**project_ids** | Option<**Vec<String>**> | Return only usage for these projects. |  |
**user_ids** | Option<**Vec<String>**> | Return only usage for these users. |  |
**api_key_ids** | Option<**Vec<String>**> | Return only usage for these API keys. |  |
**models** | Option<**Vec<String>**> | Return only usage for these models. |  |
**context_levels** | Option<**Vec<String>**> | Return only web search usage for these context levels. |  |
**group_by** | Option<**Vec<String>**> | Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model`, `context_level`, `api_source` or any combination of them. When grouped by `api_source`, results use `agents_api` for attributed Agents API activity and `unlabeled` for all other activity. Without source grouping, `api_source` is null. |  |
**limit** | Option<**i64**> | Specifies the number of buckets to return. - `bucket_width=1d`: default: 7, max: 31 - `bucket_width=1h`: default: 24, max: 168 - `bucket_width=1m`: default: 60, max: 1440  |  |
**page** | Option<**String**> | A cursor for use in pagination. Corresponding to the `next_page` field from the previous response. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
usage_web_search_calls().configuration(&configuration).start_time(..).options(&options).call().await
```

### Return type

[**models::UsageResponse**](UsageResponse.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


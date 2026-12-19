# \FineTuningApi

All URIs are relative to *https://api.openai.com/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**cancel_fine_tuning_job**](FineTuningApi.md#cancel_fine_tuning_job) | **POST** /fine_tuning/jobs/{fine_tuning_job_id}/cancel | Cancel fine-tuning
[**create_fine_tuning_checkpoint_permission**](FineTuningApi.md#create_fine_tuning_checkpoint_permission) | **POST** /fine_tuning/checkpoints/{fine_tuned_model_checkpoint}/permissions | Create checkpoint permissions
[**create_fine_tuning_job**](FineTuningApi.md#create_fine_tuning_job) | **POST** /fine_tuning/jobs | Create fine-tuning job
[**delete_fine_tuning_checkpoint_permission**](FineTuningApi.md#delete_fine_tuning_checkpoint_permission) | **DELETE** /fine_tuning/checkpoints/{fine_tuned_model_checkpoint}/permissions/{permission_id} | Delete checkpoint permission
[**list_fine_tuning_checkpoint_permissions**](FineTuningApi.md#list_fine_tuning_checkpoint_permissions) | **GET** /fine_tuning/checkpoints/{fine_tuned_model_checkpoint}/permissions | List checkpoint permissions
[**list_fine_tuning_events**](FineTuningApi.md#list_fine_tuning_events) | **GET** /fine_tuning/jobs/{fine_tuning_job_id}/events | List fine-tuning events
[**list_fine_tuning_job_checkpoints**](FineTuningApi.md#list_fine_tuning_job_checkpoints) | **GET** /fine_tuning/jobs/{fine_tuning_job_id}/checkpoints | List fine-tuning checkpoints
[**list_paginated_fine_tuning_jobs**](FineTuningApi.md#list_paginated_fine_tuning_jobs) | **GET** /fine_tuning/jobs | List fine-tuning jobs
[**pause_fine_tuning_job**](FineTuningApi.md#pause_fine_tuning_job) | **POST** /fine_tuning/jobs/{fine_tuning_job_id}/pause | Pause fine-tuning
[**resume_fine_tuning_job**](FineTuningApi.md#resume_fine_tuning_job) | **POST** /fine_tuning/jobs/{fine_tuning_job_id}/resume | Resume fine-tuning
[**retrieve_fine_tuning_job**](FineTuningApi.md#retrieve_fine_tuning_job) | **GET** /fine_tuning/jobs/{fine_tuning_job_id} | Retrieve fine-tuning job
[**run_grader**](FineTuningApi.md#run_grader) | **POST** /fine_tuning/alpha/graders/run | Run grader
[**validate_grader**](FineTuningApi.md#validate_grader) | **POST** /fine_tuning/alpha/graders/validate | Validate grader



## cancel_fine_tuning_job

> models::FineTuningJob cancel_fine_tuning_job(fine_tuning_job_id, options)
Cancel fine-tuning

This operation shut down for self-serve fine-tuning on December 15, 2026. Existing fine-tuned models can serve requests until their base model shuts down. See the [fine-tuning deprecation notice](https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning).  Immediately cancel a fine-tune job. 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**fine_tuning_job_id** | **String** | The ID of the fine-tuning job to cancel.  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
cancel_fine_tuning_job().configuration(&configuration).fine_tuning_job_id(..).options(&options).call().await
```

### Return type

[**models::FineTuningJob**](FineTuningJob.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## create_fine_tuning_checkpoint_permission

> models::ListFineTuningCheckpointPermissionResponse create_fine_tuning_checkpoint_permission(fine_tuned_model_checkpoint, create_fine_tuning_checkpoint_permission_request, options)
Create checkpoint permissions

This operation shut down for self-serve fine-tuning on December 15, 2026. Existing fine-tuned models can serve requests until their base model shuts down. See the [fine-tuning deprecation notice](https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning).  **NOTE:** Calling this endpoint requires an [admin API key](https://developers.openai.com/api/reference/resources/admin/subresources/organization/subresources/admin_api_keys).  This enables organization owners to share fine-tuned models with other projects in their organization. 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**fine_tuned_model_checkpoint** | **String** | The ID of the fine-tuned model checkpoint to create a permission for.  | [required] |
**create_fine_tuning_checkpoint_permission_request** | [**CreateFineTuningCheckpointPermissionRequest**](CreateFineTuningCheckpointPermissionRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
create_fine_tuning_checkpoint_permission().configuration(&configuration).fine_tuned_model_checkpoint(..).create_fine_tuning_checkpoint_permission_request(..).options(&options).call().await
```

### Return type

[**models::ListFineTuningCheckpointPermissionResponse**](ListFineTuningCheckpointPermissionResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## create_fine_tuning_job

> models::FineTuningJob create_fine_tuning_job(create_fine_tuning_job_request, options)
Create fine-tuning job

This operation shut down for self-serve fine-tuning on December 15, 2026. Existing fine-tuned models can serve requests until their base model shuts down. See the [fine-tuning deprecation notice](https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning).  Creates a fine-tuning job which begins the process of creating a new model from a given dataset.  Response includes details of the enqueued job including job status and the name of the fine-tuned models once complete.  [Learn more about fine-tuning](https://developers.openai.com/api/docs/guides/model-optimization) 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**create_fine_tuning_job_request** | [**CreateFineTuningJobRequest**](CreateFineTuningJobRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
create_fine_tuning_job().configuration(&configuration).create_fine_tuning_job_request(..).options(&options).call().await
```

### Return type

[**models::FineTuningJob**](FineTuningJob.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## delete_fine_tuning_checkpoint_permission

> models::DeleteFineTuningCheckpointPermissionResponse delete_fine_tuning_checkpoint_permission(fine_tuned_model_checkpoint, permission_id, options)
Delete checkpoint permission

This operation shut down for self-serve fine-tuning on December 15, 2026. Existing fine-tuned models can serve requests until their base model shuts down. See the [fine-tuning deprecation notice](https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning).  **NOTE:** This endpoint requires an [admin API key](https://developers.openai.com/api/reference/resources/admin/subresources/organization/subresources/admin_api_keys).  Organization owners can use this endpoint to delete a permission for a fine-tuned model checkpoint. 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**fine_tuned_model_checkpoint** | **String** | The ID of the fine-tuned model checkpoint to delete a permission for.  | [required] |
**permission_id** | **String** | The ID of the fine-tuned model checkpoint permission to delete.  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
delete_fine_tuning_checkpoint_permission().configuration(&configuration).fine_tuned_model_checkpoint(..).permission_id(..).options(&options).call().await
```

### Return type

[**models::DeleteFineTuningCheckpointPermissionResponse**](DeleteFineTuningCheckpointPermissionResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_fine_tuning_checkpoint_permissions

> models::ListFineTuningCheckpointPermissionResponse list_fine_tuning_checkpoint_permissions(fine_tuned_model_checkpoint, project_id, after, limit, order, options)
List checkpoint permissions

This operation shut down for self-serve fine-tuning on December 15, 2026. Existing fine-tuned models can serve requests until their base model shuts down. See the [fine-tuning deprecation notice](https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning).  **NOTE:** This endpoint requires an [admin API key](https://developers.openai.com/api/reference/resources/admin/subresources/organization/subresources/admin_api_keys).  Organization owners can use this endpoint to view all permissions for a fine-tuned model checkpoint. 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**fine_tuned_model_checkpoint** | **String** | The ID of the fine-tuned model checkpoint to get permissions for.  | [required] |
**project_id** | Option<**String**> | The ID of the project to get permissions for. |  |
**after** | Option<**String**> | Identifier for the last permission ID from the previous pagination request. |  |
**limit** | Option<**i64**> | Number of permissions to retrieve.  Defaults to `10`. |  |[default to 10]
**order** | Option<**String**> | The order in which to retrieve permissions.  Defaults to `\"descending\"`. |  |[default to descending]
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
list_fine_tuning_checkpoint_permissions().configuration(&configuration).fine_tuned_model_checkpoint(..).options(&options).call().await
```

### Return type

[**models::ListFineTuningCheckpointPermissionResponse**](ListFineTuningCheckpointPermissionResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_fine_tuning_events

> models::ListFineTuningJobEventsResponse list_fine_tuning_events(fine_tuning_job_id, after, limit, options)
List fine-tuning events

This operation shut down for self-serve fine-tuning on December 15, 2026. Existing fine-tuned models can serve requests until their base model shuts down. See the [fine-tuning deprecation notice](https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning).  Get status updates for a fine-tuning job. 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**fine_tuning_job_id** | **String** | The ID of the fine-tuning job to get events for.  | [required] |
**after** | Option<**String**> | Identifier for the last event from the previous pagination request. |  |
**limit** | Option<**i64**> | Number of events to retrieve.  Defaults to `20`. |  |[default to 20]
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
list_fine_tuning_events().configuration(&configuration).fine_tuning_job_id(..).options(&options).call().await
```

### Return type

[**models::ListFineTuningJobEventsResponse**](ListFineTuningJobEventsResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_fine_tuning_job_checkpoints

> models::ListFineTuningJobCheckpointsResponse list_fine_tuning_job_checkpoints(fine_tuning_job_id, after, limit, options)
List fine-tuning checkpoints

This operation shut down for self-serve fine-tuning on December 15, 2026. Existing fine-tuned models can serve requests until their base model shuts down. See the [fine-tuning deprecation notice](https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning).  List checkpoints for a fine-tuning job. 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**fine_tuning_job_id** | **String** | The ID of the fine-tuning job to get checkpoints for.  | [required] |
**after** | Option<**String**> | Identifier for the last checkpoint ID from the previous pagination request. |  |
**limit** | Option<**i64**> | Number of checkpoints to retrieve.  Defaults to `10`. |  |[default to 10]
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
list_fine_tuning_job_checkpoints().configuration(&configuration).fine_tuning_job_id(..).options(&options).call().await
```

### Return type

[**models::ListFineTuningJobCheckpointsResponse**](ListFineTuningJobCheckpointsResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_paginated_fine_tuning_jobs

> models::ListPaginatedFineTuningJobsResponse list_paginated_fine_tuning_jobs(after, limit, metadata, options)
List fine-tuning jobs

This operation shut down for self-serve fine-tuning on December 15, 2026. Existing fine-tuned models can serve requests until their base model shuts down. See the [fine-tuning deprecation notice](https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning).  List your organization's fine-tuning jobs 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**after** | Option<**String**> | Identifier for the last job from the previous pagination request. |  |
**limit** | Option<**i64**> | Number of fine-tuning jobs to retrieve.  Defaults to `20`. |  |[default to 20]
**metadata** | Option<**std::collections::HashMap<String, String>**> | Optional metadata filter. To filter, use the syntax `metadata[k]=v`. Omitting the parameter or passing an empty object applies no metadata filter. An empty value, such as `metadata[k]=`, filters for that key with an empty string value. To select jobs with null metadata, send the literal query string `metadata=null`. Nullable caller types do not specify how a client serializes null for a deep-object parameter. Use a raw query parameter if the client omits null. Do not combine the two query forms.  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
list_paginated_fine_tuning_jobs().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::ListPaginatedFineTuningJobsResponse**](ListPaginatedFineTuningJobsResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## pause_fine_tuning_job

> models::FineTuningJob pause_fine_tuning_job(fine_tuning_job_id, options)
Pause fine-tuning

This operation shut down for self-serve fine-tuning on December 15, 2026. Existing fine-tuned models can serve requests until their base model shuts down. See the [fine-tuning deprecation notice](https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning).  Pause a fine-tune job. 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**fine_tuning_job_id** | **String** | The ID of the fine-tuning job to pause.  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
pause_fine_tuning_job().configuration(&configuration).fine_tuning_job_id(..).options(&options).call().await
```

### Return type

[**models::FineTuningJob**](FineTuningJob.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## resume_fine_tuning_job

> models::FineTuningJob resume_fine_tuning_job(fine_tuning_job_id, options)
Resume fine-tuning

This operation shut down for self-serve fine-tuning on December 15, 2026. Existing fine-tuned models can serve requests until their base model shuts down. See the [fine-tuning deprecation notice](https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning).  Resume a fine-tune job. 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**fine_tuning_job_id** | **String** | The ID of the fine-tuning job to resume.  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
resume_fine_tuning_job().configuration(&configuration).fine_tuning_job_id(..).options(&options).call().await
```

### Return type

[**models::FineTuningJob**](FineTuningJob.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieve_fine_tuning_job

> models::FineTuningJob retrieve_fine_tuning_job(fine_tuning_job_id, options)
Retrieve fine-tuning job

This operation shut down for self-serve fine-tuning on December 15, 2026. Existing fine-tuned models can serve requests until their base model shuts down. See the [fine-tuning deprecation notice](https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning).  Get info about a fine-tuning job.  [Learn more about fine-tuning](https://developers.openai.com/api/docs/guides/model-optimization) 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**fine_tuning_job_id** | **String** | The ID of the fine-tuning job.  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieve_fine_tuning_job().configuration(&configuration).fine_tuning_job_id(..).options(&options).call().await
```

### Return type

[**models::FineTuningJob**](FineTuningJob.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## run_grader

> models::RunGraderResponse run_grader(run_grader_request, options)
Run grader

This operation shut down for self-serve fine-tuning on December 15, 2026. Existing fine-tuned models can serve requests until their base model shuts down. See the [fine-tuning deprecation notice](https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning).  Run a grader. 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**run_grader_request** | [**RunGraderRequest**](RunGraderRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
run_grader().configuration(&configuration).run_grader_request(..).options(&options).call().await
```

### Return type

[**models::RunGraderResponse**](RunGraderResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## validate_grader

> models::ValidateGraderResponse validate_grader(validate_grader_request, options)
Validate grader

This operation shut down for self-serve fine-tuning on December 15, 2026. Existing fine-tuned models can serve requests until their base model shuts down. See the [fine-tuning deprecation notice](https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning).  Validate a grader. 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**validate_grader_request** | [**ValidateGraderRequest**](ValidateGraderRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
validate_grader().configuration(&configuration).validate_grader_request(..).options(&options).call().await
```

### Return type

[**models::ValidateGraderResponse**](ValidateGraderResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


# \DefaultApi

All URIs are relative to *https://api.openai.com/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**addanexternalkeyconfigforanorganization**](DefaultApi.md#addanexternalkeyconfigforanorganization) | **POST** /organization/external_keys | Add an external key config for an organization
[**admin_api_keys_create**](DefaultApi.md#admin_api_keys_create) | **POST** /organization/admin_api_keys | Create admin API key
[**admin_api_keys_delete**](DefaultApi.md#admin_api_keys_delete) | **DELETE** /organization/admin_api_keys/{key_id} | Delete admin API key
[**admin_api_keys_get**](DefaultApi.md#admin_api_keys_get) | **GET** /organization/admin_api_keys/{key_id} | Retrieve admin API key
[**admin_api_keys_list**](DefaultApi.md#admin_api_keys_list) | **GET** /organization/admin_api_keys | List all organization and project API keys.
[**cancel_chat_session_method**](DefaultApi.md#cancel_chat_session_method) | **POST** /chatkit/sessions/{session_id}/cancel | Cancel a ChatKit session
[**create_chat_session_method**](DefaultApi.md#create_chat_session_method) | **POST** /chatkit/sessions | Create a ChatKit session
[**create_container**](DefaultApi.md#create_container) | **POST** /containers | Create container
[**create_container_file**](DefaultApi.md#create_container_file) | **POST** /containers/{container_id}/files | Create container file
[**create_container_file_multipart**](DefaultApi.md#create_container_file_multipart) | **POST** /containers/{container_id}/files | Create container file
[**create_organization_webhook_endpoint**](DefaultApi.md#create_organization_webhook_endpoint) | **POST** /organization/webhook_endpoints | Create Organization Webhook Endpoint
[**create_platformworkloadidentityfederationrule**](DefaultApi.md#create_platformworkloadidentityfederationrule) | **POST** /organization/workload_identity_providers/{workload_identity_provider_id}/federation_rules | Create Platform workload identity federation rule
[**create_platformworkloadidentityprovider**](DefaultApi.md#create_platformworkloadidentityprovider) | **POST** /organization/workload_identity_providers | Create Platform workload identity provider
[**create_webhook_endpoint**](DefaultApi.md#create_webhook_endpoint) | **POST** /webhook_endpoints | Create Webhook Endpoint
[**createahealthalertrule**](DefaultApi.md#createahealthalertrule) | **POST** /organization/health/alert_rules | Create a health alert rule
[**createan_ap_ikeyforaserviceaccount**](DefaultApi.md#createan_ap_ikeyforaserviceaccount) | **POST** /organization/projects/{project_id}/service_accounts/{service_account_id}/api_keys | Create an API key for a service account
[**createanexternalstorageconfiguration**](DefaultApi.md#createanexternalstorageconfiguration) | **POST** /organization/external_storage | Create an external storage configuration
[**createaprojecthealthalertrule**](DefaultApi.md#createaprojecthealthalertrule) | **POST** /organization/projects/{project_id}/health/alert_rules | Create a project health alert rule
[**createcontentprovenancecheck**](DefaultApi.md#createcontentprovenancecheck) | **POST** /content_provenance_checks | Create content provenance check
[**delete_container**](DefaultApi.md#delete_container) | **DELETE** /containers/{container_id} | Delete a container
[**delete_container_file**](DefaultApi.md#delete_container_file) | **DELETE** /containers/{container_id}/files/{file_id} | Delete a container file
[**delete_organization_webhook_endpoint**](DefaultApi.md#delete_organization_webhook_endpoint) | **DELETE** /organization/webhook_endpoints/{webhook_endpoint_id} | Delete Organization Webhook Endpoint
[**delete_platformworkloadidentityfederationrule**](DefaultApi.md#delete_platformworkloadidentityfederationrule) | **DELETE** /organization/workload_identity_providers/{workload_identity_provider_id}/federation_rules/{workload_identity_federation_rule_id} | Delete Platform workload identity federation rule
[**delete_platformworkloadidentityprovider**](DefaultApi.md#delete_platformworkloadidentityprovider) | **DELETE** /organization/workload_identity_providers/{workload_identity_provider_id} | Delete Platform workload identity provider
[**delete_thread_method**](DefaultApi.md#delete_thread_method) | **DELETE** /chatkit/threads/{thread_id} | Delete a ChatKit thread
[**delete_webhook_endpoint**](DefaultApi.md#delete_webhook_endpoint) | **DELETE** /webhook_endpoints/{webhook_endpoint_id} | Delete Webhook Endpoint
[**deleteahealthalertrule**](DefaultApi.md#deleteahealthalertrule) | **DELETE** /organization/health/alert_rules/{alert_rule_id} | Delete a health alert rule
[**deleteanexternalkeyconfigfortheuser_quote_sorganization**](DefaultApi.md#deleteanexternalkeyconfigfortheuser_quote_sorganization) | **DELETE** /organization/external_keys/{external_key_id} | Delete an external key config for the user's organization
[**deleteanexternalstorageconfiguration**](DefaultApi.md#deleteanexternalstorageconfiguration) | **DELETE** /organization/external_storage/{external_storage_id} | Delete an external storage configuration
[**deleteaprojecthealthalertrule**](DefaultApi.md#deleteaprojecthealthalertrule) | **DELETE** /organization/projects/{project_id}/health/alert_rules/{alert_rule_id} | Delete a project health alert rule
[**deleteorganizationspendlimit**](DefaultApi.md#deleteorganizationspendlimit) | **DELETE** /organization/spend_limit | Delete organization spend limit
[**deleteprojectspendlimit**](DefaultApi.md#deleteprojectspendlimit) | **DELETE** /organization/projects/{project_id}/spend_limit | Delete project spend limit
[**get_organization_api_key_expiry_policy**](DefaultApi.md#get_organization_api_key_expiry_policy) | **GET** /organization/api_key_expiry_policy | Retrieve organization API key expiry policy
[**get_organization_profile**](DefaultApi.md#get_organization_profile) | **GET** /organization | Get organization
[**get_project_api_key_expiry_policy**](DefaultApi.md#get_project_api_key_expiry_policy) | **GET** /organization/projects/{project_id}/api_key_expiry_policy | Retrieve project API key expiry policy
[**get_thread_method**](DefaultApi.md#get_thread_method) | **GET** /chatkit/threads/{thread_id} | Retrieve a ChatKit thread
[**getanexternalstorageconfiguration**](DefaultApi.md#getanexternalstorageconfiguration) | **GET** /organization/external_storage/{external_storage_id} | Get an external storage configuration
[**getorganizationspendlimit**](DefaultApi.md#getorganizationspendlimit) | **GET** /organization/spend_limit | Get organization spend limit
[**getorganizationtextwatermarkingsettings**](DefaultApi.md#getorganizationtextwatermarkingsettings) | **GET** /organization/text_watermarking | Get organization text watermarking settings
[**getprojectsafetyalert**](DefaultApi.md#getprojectsafetyalert) | **GET** /safety/alerts/{id} | Get project safety alert
[**getprojectspendlimit**](DefaultApi.md#getprojectspendlimit) | **GET** /organization/projects/{project_id}/spend_limit | Get project spend limit
[**getprojecttextwatermarkingsettings**](DefaultApi.md#getprojecttextwatermarkingsettings) | **GET** /organization/projects/{project_id}/text_watermarking | Get project text watermarking settings
[**getsafetycase**](DefaultApi.md#getsafetycase) | **GET** /safety/cases/{id} | Get safety case
[**list_container_files**](DefaultApi.md#list_container_files) | **GET** /containers/{container_id}/files | List container files
[**list_containers**](DefaultApi.md#list_containers) | **GET** /containers | List containers
[**list_organization_webhook_endpoints**](DefaultApi.md#list_organization_webhook_endpoints) | **GET** /organization/webhook_endpoints | List Organization Webhook Endpoints
[**list_organization_webhook_event_types**](DefaultApi.md#list_organization_webhook_event_types) | **GET** /organization/webhook_event_types | List Organization Webhook Event Types
[**list_platformworkloadidentityfederationrules**](DefaultApi.md#list_platformworkloadidentityfederationrules) | **GET** /organization/workload_identity_providers/{workload_identity_provider_id}/federation_rules | List Platform workload identity federation rules
[**list_platformworkloadidentityproviders**](DefaultApi.md#list_platformworkloadidentityproviders) | **GET** /organization/workload_identity_providers | List Platform workload identity providers
[**list_thread_items_method**](DefaultApi.md#list_thread_items_method) | **GET** /chatkit/threads/{thread_id}/items | List ChatKit thread items
[**list_threads_method**](DefaultApi.md#list_threads_method) | **GET** /chatkit/threads | List ChatKit threads
[**list_webhook_endpoints**](DefaultApi.md#list_webhook_endpoints) | **GET** /webhook_endpoints | List Webhook Endpoints
[**list_webhook_event_types**](DefaultApi.md#list_webhook_event_types) | **GET** /webhook_event_types | List Webhook Event Types
[**listexternalstorageconfigurations**](DefaultApi.md#listexternalstorageconfigurations) | **GET** /organization/external_storage | List external storage configurations
[**listhealthalertrules**](DefaultApi.md#listhealthalertrules) | **GET** /organization/health/alert_rules | List health alert rules
[**listprojecthealthalertrules**](DefaultApi.md#listprojecthealthalertrules) | **GET** /organization/projects/{project_id}/health/alert_rules | List project health alert rules
[**listtheexternalkeyconfigsregisteredontheuser_quote_sorganization**](DefaultApi.md#listtheexternalkeyconfigsregisteredontheuser_quote_sorganization) | **GET** /organization/external_keys | List the external key configs registered on the user's organization
[**organization_decisionsusage**](DefaultApi.md#organization_decisionsusage) | **GET** /organization/usage/decisions | Decisions
[**retrieve_container**](DefaultApi.md#retrieve_container) | **GET** /containers/{container_id} | Retrieve container
[**retrieve_container_file**](DefaultApi.md#retrieve_container_file) | **GET** /containers/{container_id}/files/{file_id} | Retrieve container file
[**retrieve_container_file_content**](DefaultApi.md#retrieve_container_file_content) | **GET** /containers/{container_id}/files/{file_id}/content | Retrieve container file content
[**retrieve_organization_webhook_endpoint**](DefaultApi.md#retrieve_organization_webhook_endpoint) | **GET** /organization/webhook_endpoints/{webhook_endpoint_id} | Retrieve Organization Webhook Endpoint
[**retrieve_platformworkloadidentityfederationrule**](DefaultApi.md#retrieve_platformworkloadidentityfederationrule) | **GET** /organization/workload_identity_providers/{workload_identity_provider_id}/federation_rules/{workload_identity_federation_rule_id} | Retrieve Platform workload identity federation rule
[**retrieve_platformworkloadidentityprovider**](DefaultApi.md#retrieve_platformworkloadidentityprovider) | **GET** /organization/workload_identity_providers/{workload_identity_provider_id} | Retrieve Platform workload identity provider
[**retrieve_webhook_endpoint**](DefaultApi.md#retrieve_webhook_endpoint) | **GET** /webhook_endpoints/{webhook_endpoint_id} | Retrieve Webhook Endpoint
[**retrieveahealthalert**](DefaultApi.md#retrieveahealthalert) | **GET** /organization/health/alerts/{alert_id} | Retrieve a health alert
[**retrieveahealthalertrule**](DefaultApi.md#retrieveahealthalertrule) | **GET** /organization/health/alert_rules/{alert_rule_id} | Retrieve a health alert rule
[**retrieveanexternalkeyregistration**](DefaultApi.md#retrieveanexternalkeyregistration) | **GET** /organization/external_keys/{external_key_id} | Retrieve an external key registration
[**retrieveaprojecthealthalert**](DefaultApi.md#retrieveaprojecthealthalert) | **GET** /organization/projects/{project_id}/health/alerts/{alert_id} | Retrieve a project health alert
[**retrieveaprojecthealthalertrule**](DefaultApi.md#retrieveaprojecthealthalertrule) | **GET** /organization/projects/{project_id}/health/alert_rules/{alert_rule_id} | Retrieve a project health alert rule
[**retrieveorganization_ap_ikeysettings**](DefaultApi.md#retrieveorganization_ap_ikeysettings) | **GET** /organization/api_key_settings | Retrieve organization API key settings
[**retrieveorganizationservicetiersettings**](DefaultApi.md#retrieveorganizationservicetiersettings) | **GET** /organization/service_tier_settings | Retrieve organization service tier settings
[**retrieveprojectservicetiersettings**](DefaultApi.md#retrieveprojectservicetiersettings) | **GET** /organization/projects/{project_id}/service_tier_settings | Retrieve project service tier settings
[**rotate_organization_webhook_endpoint_signing_secret**](DefaultApi.md#rotate_organization_webhook_endpoint_signing_secret) | **POST** /organization/webhook_endpoints/{webhook_endpoint_id}/rotate_secret | Rotate Organization Webhook Endpoint Signing Secret
[**rotate_webhook_endpoint_signing_secret**](DefaultApi.md#rotate_webhook_endpoint_signing_secret) | **POST** /webhook_endpoints/{webhook_endpoint_id}/rotate_secret | Rotate Webhook Endpoint Signing Secret
[**test_organization_webhook_endpoint**](DefaultApi.md#test_organization_webhook_endpoint) | **POST** /organization/webhook_endpoints/{webhook_endpoint_id}/test | Test Organization Webhook Endpoint
[**test_webhook_endpoint**](DefaultApi.md#test_webhook_endpoint) | **POST** /webhook_endpoints/{webhook_endpoint_id}/test | Test Webhook Endpoint
[**update_organization_profile**](DefaultApi.md#update_organization_profile) | **POST** /organization | Update organization
[**update_organization_webhook_endpoint**](DefaultApi.md#update_organization_webhook_endpoint) | **POST** /organization/webhook_endpoints/{webhook_endpoint_id} | Update Organization Webhook Endpoint
[**update_platformworkloadidentityfederationrule**](DefaultApi.md#update_platformworkloadidentityfederationrule) | **POST** /organization/workload_identity_providers/{workload_identity_provider_id}/federation_rules/{workload_identity_federation_rule_id} | Update Platform workload identity federation rule
[**update_platformworkloadidentityprovider**](DefaultApi.md#update_platformworkloadidentityprovider) | **POST** /organization/workload_identity_providers/{workload_identity_provider_id} | Update Platform workload identity provider
[**update_webhook_endpoint**](DefaultApi.md#update_webhook_endpoint) | **POST** /webhook_endpoints/{webhook_endpoint_id} | Update Webhook Endpoint
[**updateahealthalertrule**](DefaultApi.md#updateahealthalertrule) | **POST** /organization/health/alert_rules/{alert_rule_id} | Update a health alert rule
[**updateaprojecthealthalertrule**](DefaultApi.md#updateaprojecthealthalertrule) | **POST** /organization/projects/{project_id}/health/alert_rules/{alert_rule_id} | Update a project health alert rule
[**updateorganization_ap_ikeysettings**](DefaultApi.md#updateorganization_ap_ikeysettings) | **POST** /organization/api_key_settings | Update organization API key settings
[**updateorganizationservicetiersettings**](DefaultApi.md#updateorganizationservicetiersettings) | **POST** /organization/service_tier_settings | Update organization service tier settings
[**updateorganizationspendlimit**](DefaultApi.md#updateorganizationspendlimit) | **POST** /organization/spend_limit | Update organization spend limit
[**updateorganizationtextwatermarkingsettings**](DefaultApi.md#updateorganizationtextwatermarkingsettings) | **POST** /organization/text_watermarking | Update organization text watermarking settings
[**updateprojectservicetiersettings**](DefaultApi.md#updateprojectservicetiersettings) | **POST** /organization/projects/{project_id}/service_tier_settings | Update project service tier settings
[**updateprojectspendlimit**](DefaultApi.md#updateprojectspendlimit) | **POST** /organization/projects/{project_id}/spend_limit | Update project spend limit
[**updateprojecttextwatermarkingsettings**](DefaultApi.md#updateprojecttextwatermarkingsettings) | **POST** /organization/projects/{project_id}/text_watermarking | Update project text watermarking settings
[**validateanexternalkeyconfigfortheuser_quote_sorganization**](DefaultApi.md#validateanexternalkeyconfigfortheuser_quote_sorganization) | **POST** /organization/external_keys/{external_key_id}/validate | Validate an external key config for the user's organization
[**validateanexternalstorageconfiguration**](DefaultApi.md#validateanexternalstorageconfiguration) | **POST** /organization/external_storage/{external_storage_id}/validate | Validate an external storage configuration



## addanexternalkeyconfigforanorganization

> models::ExternalKeyResource addanexternalkeyconfigforanorganization(v1_organization_external_keys_post_request, options)
Add an external key config for an organization

Add an external key config for an organization

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**v1_organization_external_keys_post_request** | [**V1OrganizationExternalKeysPostRequest**](V1OrganizationExternalKeysPostRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
addanexternalkeyconfigforanorganization().configuration(&configuration).v1_organization_external_keys_post_request(..).options(&options).call().await
```

### Return type

[**models::ExternalKeyResource**](ExternalKeyResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## admin_api_keys_create

> models::AdminApiKeyCreateResponse admin_api_keys_create(admin_api_keys_create_request, options)
Create admin API key

Create an organization admin API key

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**admin_api_keys_create_request** | [**AdminApiKeysCreateRequest**](AdminApiKeysCreateRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
admin_api_keys_create().configuration(&configuration).admin_api_keys_create_request(..).options(&options).call().await
```

### Return type

[**models::AdminApiKeyCreateResponse**](AdminApiKeyCreateResponse.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## admin_api_keys_delete

> models::AdminApiKeysDelete200Response admin_api_keys_delete(key_id, options)
Delete admin API key

Delete an organization admin API key

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**key_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
admin_api_keys_delete().configuration(&configuration).key_id(..).options(&options).call().await
```

### Return type

[**models::AdminApiKeysDelete200Response**](AdminApiKeysDelete200Response.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## admin_api_keys_get

> models::AdminApiKey admin_api_keys_get(key_id, options)
Retrieve admin API key

Retrieve a single organization API key

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**key_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
admin_api_keys_get().configuration(&configuration).key_id(..).options(&options).call().await
```

### Return type

[**models::AdminApiKey**](AdminApiKey.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## admin_api_keys_list

> models::ApiKeyList admin_api_keys_list(after, order, limit, options)
List all organization and project API keys.

List organization API keys

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**after** | Option<**String**> |  |  |
**order** | Option<**String**> | Defaults to `\"asc\"`. |  |[default to asc]
**limit** | Option<**i64**> | Defaults to `20`. |  |[default to 20]
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
admin_api_keys_list().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::ApiKeyList**](ApiKeyList.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## cancel_chat_session_method

> models::ChatSessionResource cancel_chat_session_method(session_id, options)
Cancel a ChatKit session

Cancel an active ChatKit session and return its most recent metadata.  Cancelling prevents new requests from using the issued client secret.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**session_id** | **String** | Unique identifier for the ChatKit session to cancel. | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
cancel_chat_session_method().configuration(&configuration).session_id(..).options(&options).call().await
```

### Return type

[**models::ChatSessionResource**](ChatSessionResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## create_chat_session_method

> models::ChatSessionResource create_chat_session_method(create_chat_session_body, options)
Create a ChatKit session

Create a ChatKit session.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**create_chat_session_body** | Option<[**CreateChatSessionBody**](CreateChatSessionBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
create_chat_session_method().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::ChatSessionResource**](ChatSessionResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## create_container

> models::ContainerResource create_container(create_container_body, options)
Create container

Create Container

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**create_container_body** | Option<[**CreateContainerBody**](CreateContainerBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
create_container().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::ContainerResource**](ContainerResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## create_container_file

> models::ContainerFileResource create_container_file(container_id, create_container_file_body, options)
Create container file

Create a Container File  You can send either a multipart/form-data request with the raw file content, or a JSON request with a file ID. 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**container_id** | **String** |  | [required] |
**create_container_file_body** | [**CreateContainerFileBody**](CreateContainerFileBody.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
create_container_file().configuration(&configuration).container_id(..).create_container_file_body(..).options(&options).call().await
```

### Return type

[**models::ContainerFileResource**](ContainerFileResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json, multipart/form-data
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## create_container_file_multipart

> models::ContainerFileResource create_container_file_multipart(container_id, file_id, file, options)
Create container file

Create a Container File  You can send either a multipart/form-data request with the raw file content, or a JSON request with a file ID. 

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**container_id** | **String** |  | [required] |
**file_id** | Option<**String**> | Name of the file to create. |  |
**file** | Option<**timvw_rust_runtime::Upload**> | The File object (not file name) to be uploaded.  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
create_container_file_multipart().configuration(&configuration).container_id(..).options(&options).call().await
```

### Return type

[**models::ContainerFileResource**](ContainerFileResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: multipart/form-data
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## create_organization_webhook_endpoint

> models::OrganizationWebhookEndpointWithSecretResource create_organization_webhook_endpoint(organization_create_endpoint_body, options)
Create Organization Webhook Endpoint

Creates a webhook endpoint and returns its signing secret once. If a retry reports that the URL already exists after a lost response, list the endpoints and rotate the matching endpoint's secret.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**organization_create_endpoint_body** | [**OrganizationCreateEndpointBody**](OrganizationCreateEndpointBody.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
create_organization_webhook_endpoint().configuration(&configuration).organization_create_endpoint_body(..).options(&options).call().await
```

### Return type

[**models::OrganizationWebhookEndpointWithSecretResource**](OrganizationWebhookEndpointWithSecretResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## create_platformworkloadidentityfederationrule

> models::PlatformFederationRule create_platformworkloadidentityfederationrule(workload_identity_provider_id, create_platform_workload_identity_federation_rule_body, options)
Create Platform workload identity federation rule

Bind verified token attributes to an existing project service account.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**workload_identity_provider_id** | **String** |  | [required] |
**create_platform_workload_identity_federation_rule_body** | Option<[**CreatePlatformWorkloadIdentityFederationRuleBody**](CreatePlatformWorkloadIdentityFederationRuleBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
create_platformworkloadidentityfederationrule().configuration(&configuration).workload_identity_provider_id(..).options(&options).call().await
```

### Return type

[**models::PlatformFederationRule**](PlatformFederationRule.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## create_platformworkloadidentityprovider

> models::PlatformProvider create_platformworkloadidentityprovider(create_platform_workload_identity_provider_body, options)
Create Platform workload identity provider

Register an OIDC provider for keyless project service-account authentication.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**create_platform_workload_identity_provider_body** | Option<[**CreatePlatformWorkloadIdentityProviderBody**](CreatePlatformWorkloadIdentityProviderBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
create_platformworkloadidentityprovider().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::PlatformProvider**](PlatformProvider.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## create_webhook_endpoint

> models::WebhookEndpointWithSecretResource create_webhook_endpoint(public_create_endpoint_body, options)
Create Webhook Endpoint

Creates a webhook endpoint for the authenticated project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**public_create_endpoint_body** | Option<[**PublicCreateEndpointBody**](PublicCreateEndpointBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
create_webhook_endpoint().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::WebhookEndpointWithSecretResource**](WebhookEndpointWithSecretResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## createahealthalertrule

> models::HealthAlertRuleResource createahealthalertrule(create_health_alert_rule_body, options)
Create a health alert rule

Create an organization-owned health alert rule.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**create_health_alert_rule_body** | Option<[**CreateHealthAlertRuleBody**](CreateHealthAlertRuleBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
createahealthalertrule().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::HealthAlertRuleResource**](HealthAlertRuleResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## createan_ap_ikeyforaserviceaccount

> models::ServiceAccountApiKeyBody createan_ap_ikeyforaserviceaccount(project_id, service_account_id, create_project_service_account_api_key_body, options)
Create an API key for a service account

Creates an API key for a service account in the project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**project_id** | **String** | The ID of the project. | [required] |
**service_account_id** | **String** | The ID of the service account. | [required] |
**create_project_service_account_api_key_body** | Option<[**CreateProjectServiceAccountApiKeyBody**](CreateProjectServiceAccountApiKeyBody.md)> | The service account API key create request payload. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
createan_ap_ikeyforaserviceaccount().configuration(&configuration).project_id(..).service_account_id(..).options(&options).call().await
```

### Return type

[**models::ServiceAccountApiKeyBody**](ServiceAccountApiKeyBody.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## createanexternalstorageconfiguration

> models::ExternalStorageCreateResource createanexternalstorageconfiguration(create_external_storage_body, options)
Create an external storage configuration

Register one customer-managed external storage configuration.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**create_external_storage_body** | [**CreateExternalStorageBody**](CreateExternalStorageBody.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
createanexternalstorageconfiguration().configuration(&configuration).create_external_storage_body(..).options(&options).call().await
```

### Return type

[**models::ExternalStorageCreateResource**](ExternalStorageCreateResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## createaprojecthealthalertrule

> models::HealthAlertRuleResource createaprojecthealthalertrule(project_id, create_health_alert_rule_body, options)
Create a project health alert rule

Create a project-owned health alert rule. Project filters are bound to the URL project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**project_id** | **String** |  | [required] |
**create_health_alert_rule_body** | Option<[**CreateHealthAlertRuleBody**](CreateHealthAlertRuleBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
createaprojecthealthalertrule().configuration(&configuration).project_id(..).options(&options).call().await
```

### Return type

[**models::HealthAlertRuleResource**](HealthAlertRuleResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## createcontentprovenancecheck

> models::ProvenanceResource createcontentprovenancecheck(file, options)
Create content provenance check

Check whether an image or audio file contains known OpenAI provenance signals. [Learn more about content provenance](https://developers.openai.com/api/docs/guides/content-provenance).  If `not_detected`, it means the tool did not find supported signals in the uploaded file. The content could still have been generated by OpenAI if the metadata was stripped or has evidence of tampering, the watermark was degraded, it comes from a legacy generation model, or it was created before provenance signals were available. Content could also still be AI-generated by another company's model, which the tool currently does not detect.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**file** | **timvw_rust_runtime::Upload** | The image or audio file to check for supported OpenAI provenance signals. Supported image formats are PNG, JPEG, WebP, and GIF (including animated GIFs). | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
createcontentprovenancecheck().configuration(&configuration).file(..).options(&options).call().await
```

### Return type

[**models::ProvenanceResource**](ProvenanceResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: multipart/form-data
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## delete_container

> models::DeleteContainer200Response delete_container(container_id, options)
Delete a container

Delete Container

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**container_id** | **String** | The ID of the container to delete. | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
delete_container().configuration(&configuration).container_id(..).options(&options).call().await
```

### Return type

[**models::DeleteContainer200Response**](DeleteContainer200Response.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## delete_container_file

> models::DeleteContainerFile200Response delete_container_file(container_id, file_id, options)
Delete a container file

Delete Container File

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**container_id** | **String** |  | [required] |
**file_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
delete_container_file().configuration(&configuration).container_id(..).file_id(..).options(&options).call().await
```

### Return type

[**models::DeleteContainerFile200Response**](DeleteContainerFile200Response.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## delete_organization_webhook_endpoint

> models::OrganizationDeletedWebhookEndpointResource delete_organization_webhook_endpoint(webhook_endpoint_id, options)
Delete Organization Webhook Endpoint

Deletes a webhook endpoint for the authenticated organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**webhook_endpoint_id** | **String** | The ID of the webhook endpoint. | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
delete_organization_webhook_endpoint().configuration(&configuration).webhook_endpoint_id(..).options(&options).call().await
```

### Return type

[**models::OrganizationDeletedWebhookEndpointResource**](OrganizationDeletedWebhookEndpointResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## delete_platformworkloadidentityfederationrule

> models::PlatformFederationRuleDeletedResource delete_platformworkloadidentityfederationrule(workload_identity_provider_id, workload_identity_federation_rule_id, options)
Delete Platform workload identity federation rule

Delete a federation rule to a project service account.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**workload_identity_provider_id** | **String** |  | [required] |
**workload_identity_federation_rule_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
delete_platformworkloadidentityfederationrule().configuration(&configuration).workload_identity_provider_id(..).workload_identity_federation_rule_id(..).options(&options).call().await
```

### Return type

[**models::PlatformFederationRuleDeletedResource**](PlatformFederationRuleDeletedResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## delete_platformworkloadidentityprovider

> models::PlatformProviderDeletedResource delete_platformworkloadidentityprovider(workload_identity_provider_id, options)
Delete Platform workload identity provider

Delete a provider after deleting all its federation rules.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**workload_identity_provider_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
delete_platformworkloadidentityprovider().configuration(&configuration).workload_identity_provider_id(..).options(&options).call().await
```

### Return type

[**models::PlatformProviderDeletedResource**](PlatformProviderDeletedResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## delete_thread_method

> models::DeletedThreadResource delete_thread_method(thread_id, options)
Delete a ChatKit thread

Delete a ChatKit thread along with its items and stored attachments.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**thread_id** | **String** | Identifier of the ChatKit thread to delete. | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
delete_thread_method().configuration(&configuration).thread_id(..).options(&options).call().await
```

### Return type

[**models::DeletedThreadResource**](DeletedThreadResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## delete_webhook_endpoint

> models::DeletedWebhookEndpointResource delete_webhook_endpoint(webhook_endpoint_id, options)
Delete Webhook Endpoint

Deletes a webhook endpoint for the authenticated project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**webhook_endpoint_id** | **String** | The ID of the webhook endpoint to delete. | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
delete_webhook_endpoint().configuration(&configuration).webhook_endpoint_id(..).options(&options).call().await
```

### Return type

[**models::DeletedWebhookEndpointResource**](DeletedWebhookEndpointResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## deleteahealthalertrule

> models::DeletedHealthAlertRuleResource deleteahealthalertrule(alert_rule_id, expected_version, options)
Delete a health alert rule

Delete an organization-owned health alert rule using its current version.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**alert_rule_id** | **String** |  | [required] |
**expected_version** | **i64** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
deleteahealthalertrule().configuration(&configuration).alert_rule_id(..).expected_version(..).options(&options).call().await
```

### Return type

[**models::DeletedHealthAlertRuleResource**](DeletedHealthAlertRuleResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## deleteanexternalkeyconfigfortheuser_quote_sorganization

> models::ExternalKeyResource deleteanexternalkeyconfigfortheuser_quote_sorganization(external_key_id, options)
Delete an external key config for the user's organization

Delete an external key config for the user's organization

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**external_key_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
deleteanexternalkeyconfigfortheuser_quote_sorganization().configuration(&configuration).external_key_id(..).options(&options).call().await
```

### Return type

[**models::ExternalKeyResource**](ExternalKeyResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## deleteanexternalstorageconfiguration

> models::ExternalStorageDeletedResource deleteanexternalstorageconfiguration(external_storage_id, options)
Delete an external storage configuration

Disconnect a customer-managed external storage configuration. Removing the project's last configuration restores organization-default retention if customer-managed retention was active. Repeating a deletion also completes any interrupted retention update. Cloud storage is unchanged.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**external_storage_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
deleteanexternalstorageconfiguration().configuration(&configuration).external_storage_id(..).options(&options).call().await
```

### Return type

[**models::ExternalStorageDeletedResource**](ExternalStorageDeletedResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## deleteaprojecthealthalertrule

> models::DeletedHealthAlertRuleResource deleteaprojecthealthalertrule(alert_rule_id, project_id, expected_version, options)
Delete a project health alert rule

Delete a project-owned health alert rule using its current version.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**alert_rule_id** | **String** |  | [required] |
**project_id** | **String** |  | [required] |
**expected_version** | **i64** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
deleteaprojecthealthalertrule().configuration(&configuration).alert_rule_id(..).project_id(..).expected_version(..).options(&options).call().await
```

### Return type

[**models::DeletedHealthAlertRuleResource**](DeletedHealthAlertRuleResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## deleteorganizationspendlimit

> models::OrganizationSpendLimitDeletedResource deleteorganizationspendlimit(options)
Delete organization spend limit

Delete the organization's hard spend limit.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
deleteorganizationspendlimit().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::OrganizationSpendLimitDeletedResource**](OrganizationSpendLimitDeletedResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## deleteprojectspendlimit

> models::ProjectSpendLimitDeletedResource deleteprojectspendlimit(project_id, options)
Delete project spend limit

Delete a project's hard spend limit.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**project_id** | **String** | The ID of the project whose hard spend limit is being managed. | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
deleteprojectspendlimit().configuration(&configuration).project_id(..).options(&options).call().await
```

### Return type

[**models::ProjectSpendLimitDeletedResource**](ProjectSpendLimitDeletedResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## get_organization_api_key_expiry_policy

> models::OrganizationApiKeyExpiryPolicyResource get_organization_api_key_expiry_policy(options)
Retrieve organization API key expiry policy

Retrieve the organization's API key expiry policy. A null maximum means the organization does not require expiration. Individual projects can set a stricter limit.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
get_organization_api_key_expiry_policy().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::OrganizationApiKeyExpiryPolicyResource**](OrganizationApiKeyExpiryPolicyResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## get_organization_profile

> models::TypedOrganizationResource get_organization_profile(options)
Get organization

Retrieve the organization bound to the Admin API key. Requires organization.read.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
get_organization_profile().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::TypedOrganizationResource**](TypedOrganizationResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## get_project_api_key_expiry_policy

> models::ProjectApiKeyExpiryPolicyResource get_project_api_key_expiry_policy(project_id, options)
Retrieve project API key expiry policy

Retrieve the project's saved API key expiry limit and the effective limit. The shorter limit applies. If only one limit is set, it applies. When the limits are equal, `effective_max_expiry_seconds.source` is `project`. If `effective_max_expiry_seconds` is null, expiration is optional.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**project_id** | **String** | The ID of the project | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
get_project_api_key_expiry_policy().configuration(&configuration).project_id(..).options(&options).call().await
```

### Return type

[**models::ProjectApiKeyExpiryPolicyResource**](ProjectApiKeyExpiryPolicyResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## get_thread_method

> models::ThreadResource get_thread_method(thread_id, options)
Retrieve a ChatKit thread

Retrieve a ChatKit thread by its identifier.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**thread_id** | **String** | Identifier of the ChatKit thread to retrieve. | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
get_thread_method().configuration(&configuration).thread_id(..).options(&options).call().await
```

### Return type

[**models::ThreadResource**](ThreadResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## getanexternalstorageconfiguration

> models::ExternalStorageResponse getanexternalstorageconfiguration(external_storage_id, options)
Get an external storage configuration

Get one customer-managed external storage configuration.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**external_storage_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
getanexternalstorageconfiguration().configuration(&configuration).external_storage_id(..).options(&options).call().await
```

### Return type

[**models::ExternalStorageResponse**](ExternalStorageResponse.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## getorganizationspendlimit

> models::OrganizationSpendLimitResource getorganizationspendlimit(options)
Get organization spend limit

Get the organization's hard spend limit.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
getorganizationspendlimit().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::OrganizationSpendLimitResource**](OrganizationSpendLimitResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## getorganizationtextwatermarkingsettings

> models::OrganizationTextWatermarkingResource getorganizationtextwatermarkingsettings(options)
Get organization text watermarking settings

Get the organization's default text watermarking model selection. Available only to organizations enabled for text watermarking. Otherwise, returns HTTP 403 with code text_watermarking_unavailable, even with a valid Admin API key.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
getorganizationtextwatermarkingsettings().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::OrganizationTextWatermarkingResource**](OrganizationTextWatermarkingResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## getprojectsafetyalert

> models::SafetyAlertResource getprojectsafetyalert(id, options)
Get project safety alert

Get a safety alert belonging to the authenticated API project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**id** | **String** | Project safety alert ID | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
getprojectsafetyalert().configuration(&configuration).id(..).options(&options).call().await
```

### Return type

[**models::SafetyAlertResource**](SafetyAlertResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## getprojectspendlimit

> models::ProjectSpendLimitResource getprojectspendlimit(project_id, options)
Get project spend limit

Get a project's hard spend limit.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**project_id** | **String** | The ID of the project whose hard spend limit is being managed. | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
getprojectspendlimit().configuration(&configuration).project_id(..).options(&options).call().await
```

### Return type

[**models::ProjectSpendLimitResource**](ProjectSpendLimitResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## getprojecttextwatermarkingsettings

> models::ProjectTextWatermarkingResource getprojecttextwatermarkingsettings(project_id, options)
Get project text watermarking settings

Get a project's effective text watermarking model selection. If the project cannot see all selected fine-tuned models, the read fails with HTTP 409 and `error.code` set to `text_watermarking_selection_incomplete`. Restore access to read the full list. The saved selection stays intact. Available only to organizations enabled for text watermarking. Otherwise, returns HTTP 403 with code text_watermarking_unavailable, even with a valid Admin API key.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**project_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
getprojecttextwatermarkingsettings().configuration(&configuration).project_id(..).options(&options).call().await
```

### Return type

[**models::ProjectTextWatermarkingResource**](ProjectTextWatermarkingResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## getsafetycase

> models::SafetyCaseResource getsafetycase(id, options)
Get safety case

Get a safety case by ID.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**id** | **String** | Safety case ID | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
getsafetycase().configuration(&configuration).id(..).options(&options).call().await
```

### Return type

[**models::SafetyCaseResource**](SafetyCaseResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_container_files

> models::ContainerFileListResource list_container_files(container_id, limit, order, after, options)
List container files

List Container files

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**container_id** | **String** |  | [required] |
**limit** | Option<**i64**> | A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.  Defaults to `20`. |  |[default to 20]
**order** | Option<**String**> | Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.  Defaults to `\"desc\"`. |  |[default to desc]
**after** | Option<**String**> | A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
list_container_files().configuration(&configuration).container_id(..).options(&options).call().await
```

### Return type

[**models::ContainerFileListResource**](ContainerFileListResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_containers

> models::ContainerListResource list_containers(limit, order, after, name, options)
List containers

List Containers

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**limit** | Option<**i64**> | A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.  Defaults to `20`. |  |[default to 20]
**order** | Option<**String**> | Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.  Defaults to `\"desc\"`. |  |[default to desc]
**after** | Option<**String**> | A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.  |  |
**name** | Option<**String**> | Filter results by container name. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
list_containers().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::ContainerListResource**](ContainerListResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_organization_webhook_endpoints

> models::OrganizationWebhookEndpointListResource list_organization_webhook_endpoints(limit, after, order, options)
List Organization Webhook Endpoints

Returns webhook endpoints for the authenticated organization in creation order.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**limit** | Option<**i64**> | Maximum number of webhook endpoints to return. Defaults to 20. |  |
**after** | Option<**String**> | ID of the last webhook endpoint from the previous page. |  |
**order** | Option<[**CreationOrder**](CreationOrder.md)> | Creation order, with ID as the tie-breaker. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
list_organization_webhook_endpoints().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::OrganizationWebhookEndpointListResource**](OrganizationWebhookEndpointListResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_organization_webhook_event_types

> models::OrganizationWebhookEventTypeListResource list_organization_webhook_event_types(options)
List Organization Webhook Event Types

Returns webhook event types visible to the authenticated organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
list_organization_webhook_event_types().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::OrganizationWebhookEventTypeListResource**](OrganizationWebhookEventTypeListResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_platformworkloadidentityfederationrules

> models::PlatformFederationRuleListResource list_platformworkloadidentityfederationrules(workload_identity_provider_id, limit, order, after, service_account_id, options)
List Platform workload identity federation rules

List the provider's federation rules to project service accounts.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**workload_identity_provider_id** | **String** |  | [required] |
**limit** | Option<**i64**> |  |  |
**order** | Option<[**ListPlatformworkloadidentityfederationrulesOrderParameter**](ListPlatformworkloadidentityfederationrulesOrderParameter.md)> |  |  |
**after** | Option<**String**> |  |  |
**service_account_id** | Option<**String**> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
list_platformworkloadidentityfederationrules().configuration(&configuration).workload_identity_provider_id(..).options(&options).call().await
```

### Return type

[**models::PlatformFederationRuleListResource**](PlatformFederationRuleListResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_platformworkloadidentityproviders

> models::PlatformProviderListResource list_platformworkloadidentityproviders(limit, order, after, options)
List Platform workload identity providers

List OIDC providers in the authenticated Admin API key's organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**limit** | Option<**i64**> |  |  |
**order** | Option<[**ListPlatformworkloadidentityprovidersOrderParameter**](ListPlatformworkloadidentityprovidersOrderParameter.md)> |  |  |
**after** | Option<**String**> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
list_platformworkloadidentityproviders().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::PlatformProviderListResource**](PlatformProviderListResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_thread_items_method

> models::ThreadItemListResource list_thread_items_method(thread_id, limit, order, after, before, options)
List ChatKit thread items

List items that belong to a ChatKit thread.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**thread_id** | **String** | Identifier of the ChatKit thread whose items are requested. | [required] |
**limit** | Option<**i64**> | Maximum number of thread items to return. Defaults to 20. |  |
**order** | Option<[**OrderEnum**](OrderEnum.md)> | Sort order for results by creation time. Defaults to `desc`. |  |
**after** | Option<**String**> | List items created after this thread item ID. Defaults to null for the first page. |  |
**before** | Option<**String**> | List items created before this thread item ID. Defaults to null for the newest results. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
list_thread_items_method().configuration(&configuration).thread_id(..).options(&options).call().await
```

### Return type

[**models::ThreadItemListResource**](ThreadItemListResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_threads_method

> models::ThreadListResource list_threads_method(limit, order, after, before, user, options)
List ChatKit threads

List ChatKit threads with optional pagination and user filters.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**limit** | Option<**i64**> | Maximum number of thread items to return. Defaults to 20. |  |
**order** | Option<[**OrderEnum**](OrderEnum.md)> | Sort order for results by creation time. Defaults to `desc`. |  |
**after** | Option<**String**> | List items created after this thread item ID. Defaults to null for the first page. |  |
**before** | Option<**String**> | List items created before this thread item ID. Defaults to null for the newest results. |  |
**user** | Option<**String**> | Filter threads that belong to this user identifier. Defaults to null to return all users. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
list_threads_method().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::ThreadListResource**](ThreadListResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_webhook_endpoints

> models::WebhookEndpointListResource list_webhook_endpoints(limit, after, options)
List Webhook Endpoints

Returns webhook endpoints for the authenticated project in newest-first order.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**limit** | Option<**i64**> | Maximum number of webhook endpoints to return. Defaults to 20. |  |
**after** | Option<**String**> | ID of the last webhook endpoint from the previous page. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
list_webhook_endpoints().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::WebhookEndpointListResource**](WebhookEndpointListResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_webhook_event_types

> models::WebhookEventTypeListResource list_webhook_event_types(options)
List Webhook Event Types

Returns webhook event types visible to the authenticated project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
list_webhook_event_types().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::WebhookEventTypeListResource**](WebhookEventTypeListResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## listexternalstorageconfigurations

> models::ExternalStorageListResource listexternalstorageconfigurations(project_id, after, order, limit, options)
List external storage configurations

List the organization's customer-managed external storage configurations.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**project_id** | Option<**String**> |  |  |
**after** | Option<**String**> | Return external storage configurations after this ID. |  |
**order** | Option<[**ExternalStorageOrder**](ExternalStorageOrder.md)> |  |  |
**limit** | Option<**i64**> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
listexternalstorageconfigurations().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::ExternalStorageListResource**](ExternalStorageListResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## listhealthalertrules

> models::HealthAlertRulePageResource listhealthalertrules(r#type, enabled, limit, page, options)
List health alert rules

List organization-owned health alert rules. Follow next even when a page has no data.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**r#type** | Option<[**RuleType**](RuleType.md)> |  |  |
**enabled** | Option<**bool**> |  |  |
**limit** | Option<**i64**> |  |  |
**page** | Option<**String**> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
listhealthalertrules().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::HealthAlertRulePageResource**](HealthAlertRulePageResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## listprojecthealthalertrules

> models::HealthAlertRulePageResource listprojecthealthalertrules(project_id, r#type, enabled, limit, page, options)
List project health alert rules

List health alert rules owned by this project. Follow next even when a page has no data.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**project_id** | **String** |  | [required] |
**r#type** | Option<[**RuleType**](RuleType.md)> |  |  |
**enabled** | Option<**bool**> |  |  |
**limit** | Option<**i64**> |  |  |
**page** | Option<**String**> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
listprojecthealthalertrules().configuration(&configuration).project_id(..).options(&options).call().await
```

### Return type

[**models::HealthAlertRulePageResource**](HealthAlertRulePageResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## listtheexternalkeyconfigsregisteredontheuser_quote_sorganization

> models::ListExternalKeysResource listtheexternalkeyconfigsregisteredontheuser_quote_sorganization(limit, order, after, purpose, options)
List the external key configs registered on the user's organization

List the external key configs registered on the user's organization

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**limit** | Option<**i64**> |  |  |
**order** | Option<[**OrderEnum**](OrderEnum.md)> |  |  |
**after** | Option<**String**> |  |  |
**purpose** | Option<[**ExternalKeyPurpose**](ExternalKeyPurpose.md)> | Filter by key purpose. When omitted, returns keys of all purposes. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
listtheexternalkeyconfigsregisteredontheuser_quote_sorganization().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::ListExternalKeysResource**](ListExternalKeysResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## organization_decisionsusage

> models::PublicDecisionsUsageResponseResource organization_decisionsusage(start_time, end_time, bucket_width, limit, page, project_ids, group_by, user_ids, api_key_ids, models, batch, options)
Decisions

Get Decisions API usage details for the organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**start_time** | **i64** | Start time (Unix seconds) of the query time range, inclusive. | [required] |
**end_time** | Option<**i64**> | End time (Unix seconds) of the query time range, exclusive. |  |
**bucket_width** | Option<[**DecisionsUsageBucketWidth**](DecisionsUsageBucketWidth.md)> | Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`. |  |
**limit** | Option<**i64**> | Specifies the number of buckets to return. - `bucket_width=1d`: default: 7, max: 31 - `bucket_width=1h`: default: 24, max: 168 - `bucket_width=1m`: default: 60, max: 1440 |  |
**page** | Option<**String**> | A cursor for use in pagination. Corresponding to the `next_page` field from the previous response. |  |
**project_ids** | Option<**Vec<String>**> | Return only usage for these projects. |  |
**group_by** | Option<[**Vec<models::DecisionsUsageGroupBy>**](DecisionsUsageGroupBy.md)> | Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model`, `batch`, `service_tier`, `api_source` or any combination of them. When grouped by `api_source`, results use `agents_api` for attributed Agents API activity and `unlabeled` for all other activity. Without source grouping, `api_source` is null. |  |
**user_ids** | Option<**Vec<String>**> | Return only usage for these users. |  |
**api_key_ids** | Option<**Vec<String>**> | Return only usage for these API keys. |  |
**models** | Option<**Vec<String>**> | Return only usage for these models. |  |
**batch** | Option<**bool**> | If `true`, return batch jobs only. If `false`, return non-batch jobs only. By default, return both. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
organization_decisionsusage().configuration(&configuration).start_time(..).options(&options).call().await
```

### Return type

[**models::PublicDecisionsUsageResponseResource**](PublicDecisionsUsageResponseResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieve_container

> models::ContainerResource retrieve_container(container_id, options)
Retrieve container

Retrieve Container

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**container_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieve_container().configuration(&configuration).container_id(..).options(&options).call().await
```

### Return type

[**models::ContainerResource**](ContainerResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieve_container_file

> models::ContainerFileResource retrieve_container_file(container_id, file_id, options)
Retrieve container file

Retrieve Container File

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**container_id** | **String** |  | [required] |
**file_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieve_container_file().configuration(&configuration).container_id(..).file_id(..).options(&options).call().await
```

### Return type

[**models::ContainerFileResource**](ContainerFileResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieve_container_file_content

> std::path::PathBuf retrieve_container_file_content(container_id, file_id, options)
Retrieve container file content

Retrieve Container File Content

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**container_id** | **String** |  | [required] |
**file_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieve_container_file_content().configuration(&configuration).container_id(..).file_id(..).options(&options).call().await
```

### Return type

**std::path::PathBuf**

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: */*, application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieve_organization_webhook_endpoint

> models::OrganizationWebhookEndpointBody retrieve_organization_webhook_endpoint(webhook_endpoint_id, options)
Retrieve Organization Webhook Endpoint

Retrieves a webhook endpoint for the authenticated organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**webhook_endpoint_id** | **String** | The ID of the webhook endpoint. | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieve_organization_webhook_endpoint().configuration(&configuration).webhook_endpoint_id(..).options(&options).call().await
```

### Return type

[**models::OrganizationWebhookEndpointBody**](OrganizationWebhookEndpointBody.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieve_platformworkloadidentityfederationrule

> models::PlatformFederationRule retrieve_platformworkloadidentityfederationrule(workload_identity_provider_id, workload_identity_federation_rule_id, options)
Retrieve Platform workload identity federation rule

Retrieve a federation rule owned by the authenticated organization and provider.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**workload_identity_provider_id** | **String** |  | [required] |
**workload_identity_federation_rule_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieve_platformworkloadidentityfederationrule().configuration(&configuration).workload_identity_provider_id(..).workload_identity_federation_rule_id(..).options(&options).call().await
```

### Return type

[**models::PlatformFederationRule**](PlatformFederationRule.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieve_platformworkloadidentityprovider

> models::PlatformProvider retrieve_platformworkloadidentityprovider(workload_identity_provider_id, options)
Retrieve Platform workload identity provider

Retrieve an OIDC provider in the authenticated organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**workload_identity_provider_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieve_platformworkloadidentityprovider().configuration(&configuration).workload_identity_provider_id(..).options(&options).call().await
```

### Return type

[**models::PlatformProvider**](PlatformProvider.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieve_webhook_endpoint

> models::WebhookEndpointBody retrieve_webhook_endpoint(webhook_endpoint_id, options)
Retrieve Webhook Endpoint

Retrieves a webhook endpoint for the authenticated project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**webhook_endpoint_id** | **String** | The ID of the webhook endpoint to retrieve. | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieve_webhook_endpoint().configuration(&configuration).webhook_endpoint_id(..).options(&options).call().await
```

### Return type

[**models::WebhookEndpointBody**](WebhookEndpointBody.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieveahealthalert

> models::HealthAlertResource retrieveahealthalert(alert_id, options)
Retrieve a health alert

Retrieve an immutable trigger or recovery snapshot, retained for 30 days.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**alert_id** | **String** | The notification ID from the webhook's data.id. | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieveahealthalert().configuration(&configuration).alert_id(..).options(&options).call().await
```

### Return type

[**models::HealthAlertResource**](HealthAlertResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieveahealthalertrule

> models::HealthAlertRuleResource retrieveahealthalertrule(alert_rule_id, options)
Retrieve a health alert rule

Retrieve the current configuration of an organization-owned health alert rule.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**alert_rule_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieveahealthalertrule().configuration(&configuration).alert_rule_id(..).options(&options).call().await
```

### Return type

[**models::HealthAlertRuleResource**](HealthAlertRuleResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieveanexternalkeyregistration

> models::ExternalKeyResource retrieveanexternalkeyregistration(external_key_id, options)
Retrieve an external key registration

Retrieve a stored external key registration for the user's organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**external_key_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieveanexternalkeyregistration().configuration(&configuration).external_key_id(..).options(&options).call().await
```

### Return type

[**models::ExternalKeyResource**](ExternalKeyResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieveaprojecthealthalert

> models::HealthAlertResource retrieveaprojecthealthalert(alert_id, project_id, options)
Retrieve a project health alert

Retrieve a retained notification owned by this project using an organization Admin API key.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**alert_id** | **String** | The notification ID from the webhook's data.id. | [required] |
**project_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieveaprojecthealthalert().configuration(&configuration).alert_id(..).project_id(..).options(&options).call().await
```

### Return type

[**models::HealthAlertResource**](HealthAlertResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieveaprojecthealthalertrule

> models::HealthAlertRuleResource retrieveaprojecthealthalertrule(alert_rule_id, project_id, options)
Retrieve a project health alert rule

Retrieve the current configuration of a health alert rule owned by this project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**alert_rule_id** | **String** |  | [required] |
**project_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieveaprojecthealthalertrule().configuration(&configuration).alert_rule_id(..).project_id(..).options(&options).call().await
```

### Return type

[**models::HealthAlertRuleResource**](HealthAlertRuleResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieveorganization_ap_ikeysettings

> models::OrganizationApiKeySettingsResource retrieveorganization_ap_ikeysettings(options)
Retrieve organization API key settings

Retrieve the organization policy for creating new project-attached keys.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieveorganization_ap_ikeysettings().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::OrganizationApiKeySettingsResource**](OrganizationApiKeySettingsResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieveorganizationservicetiersettings

> models::OrganizationServiceTierSettingsResource retrieveorganizationservicetiersettings(options)
Retrieve organization service tier settings

Retrieve the enabled tiers for the organization bound to the Admin API key.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieveorganizationservicetiersettings().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::OrganizationServiceTierSettingsResource**](OrganizationServiceTierSettingsResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## retrieveprojectservicetiersettings

> models::ProjectServiceTierSettingsResource retrieveprojectservicetiersettings(project_id, options)
Retrieve project service tier settings

Retrieve the configured default and enabled service tiers for a project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**project_id** | **String** | The ID of the project | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
retrieveprojectservicetiersettings().configuration(&configuration).project_id(..).options(&options).call().await
```

### Return type

[**models::ProjectServiceTierSettingsResource**](ProjectServiceTierSettingsResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## rotate_organization_webhook_endpoint_signing_secret

> models::OrganizationWebhookEndpointWithSecretResource rotate_organization_webhook_endpoint_signing_secret(webhook_endpoint_id, organization_rotate_secret_body, options)
Rotate Organization Webhook Endpoint Signing Secret

Rotates the signing secret for a webhook endpoint in the authenticated organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**webhook_endpoint_id** | **String** | The ID of the webhook endpoint. | [required] |
**organization_rotate_secret_body** | Option<[**OrganizationRotateSecretBody**](OrganizationRotateSecretBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
rotate_organization_webhook_endpoint_signing_secret().configuration(&configuration).webhook_endpoint_id(..).options(&options).call().await
```

### Return type

[**models::OrganizationWebhookEndpointWithSecretResource**](OrganizationWebhookEndpointWithSecretResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## rotate_webhook_endpoint_signing_secret

> models::WebhookEndpointWithSecretResource rotate_webhook_endpoint_signing_secret(webhook_endpoint_id, public_rotate_secret_body, options)
Rotate Webhook Endpoint Signing Secret

Rotates the signing secret for a webhook endpoint in the authenticated project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**webhook_endpoint_id** | **String** | The ID of the webhook endpoint whose signing secret will be rotated. | [required] |
**public_rotate_secret_body** | Option<[**PublicRotateSecretBody**](PublicRotateSecretBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
rotate_webhook_endpoint_signing_secret().configuration(&configuration).webhook_endpoint_id(..).options(&options).call().await
```

### Return type

[**models::WebhookEndpointWithSecretResource**](WebhookEndpointWithSecretResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## test_organization_webhook_endpoint

> models::OrganizationWebhookEndpointTestResultResource test_organization_webhook_endpoint(webhook_endpoint_id, organization_test_endpoint_body, options)
Test Organization Webhook Endpoint

Sends a sample event to a webhook endpoint for the authenticated organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**webhook_endpoint_id** | **String** | The ID of the webhook endpoint. | [required] |
**organization_test_endpoint_body** | [**OrganizationTestEndpointBody**](OrganizationTestEndpointBody.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
test_organization_webhook_endpoint().configuration(&configuration).webhook_endpoint_id(..).organization_test_endpoint_body(..).options(&options).call().await
```

### Return type

[**models::OrganizationWebhookEndpointTestResultResource**](OrganizationWebhookEndpointTestResultResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## test_webhook_endpoint

> models::WebhookEndpointTestResultResource test_webhook_endpoint(webhook_endpoint_id, public_test_endpoint_body, options)
Test Webhook Endpoint

Sends a sample event to a webhook endpoint for the authenticated project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**webhook_endpoint_id** | **String** | The ID of the webhook endpoint to test. | [required] |
**public_test_endpoint_body** | Option<[**PublicTestEndpointBody**](PublicTestEndpointBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
test_webhook_endpoint().configuration(&configuration).webhook_endpoint_id(..).options(&options).call().await
```

### Return type

[**models::WebhookEndpointTestResultResource**](WebhookEndpointTestResultResource.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## update_organization_profile

> models::TypedOrganizationResource update_organization_profile(update_organization_profile_body, options)
Update organization

Update the organization bound to the Admin API key. Requires organization.write.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**update_organization_profile_body** | [**UpdateOrganizationProfileBody**](UpdateOrganizationProfileBody.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
update_organization_profile().configuration(&configuration).update_organization_profile_body(..).options(&options).call().await
```

### Return type

[**models::TypedOrganizationResource**](TypedOrganizationResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## update_organization_webhook_endpoint

> models::OrganizationWebhookEndpointBody update_organization_webhook_endpoint(webhook_endpoint_id, organization_update_endpoint_body, options)
Update Organization Webhook Endpoint

Updates a webhook endpoint for the authenticated organization.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**webhook_endpoint_id** | **String** | The ID of the webhook endpoint. | [required] |
**organization_update_endpoint_body** | Option<[**OrganizationUpdateEndpointBody**](OrganizationUpdateEndpointBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
update_organization_webhook_endpoint().configuration(&configuration).webhook_endpoint_id(..).options(&options).call().await
```

### Return type

[**models::OrganizationWebhookEndpointBody**](OrganizationWebhookEndpointBody.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## update_platformworkloadidentityfederationrule

> models::PlatformFederationRule update_platformworkloadidentityfederationrule(workload_identity_provider_id, workload_identity_federation_rule_id, update_platform_workload_identity_federation_rule_body, options)
Update Platform workload identity federation rule

Update supplied matcher, permission, metadata, or enabled fields.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**workload_identity_provider_id** | **String** |  | [required] |
**workload_identity_federation_rule_id** | **String** |  | [required] |
**update_platform_workload_identity_federation_rule_body** | Option<[**UpdatePlatformWorkloadIdentityFederationRuleBody**](UpdatePlatformWorkloadIdentityFederationRuleBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
update_platformworkloadidentityfederationrule().configuration(&configuration).workload_identity_provider_id(..).workload_identity_federation_rule_id(..).options(&options).call().await
```

### Return type

[**models::PlatformFederationRule**](PlatformFederationRule.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## update_platformworkloadidentityprovider

> models::PlatformProvider update_platformworkloadidentityprovider(workload_identity_provider_id, update_platform_workload_identity_provider_body, options)
Update Platform workload identity provider

Update supplied provider fields, preserving omitted fields.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**workload_identity_provider_id** | **String** |  | [required] |
**update_platform_workload_identity_provider_body** | Option<[**UpdatePlatformWorkloadIdentityProviderBody**](UpdatePlatformWorkloadIdentityProviderBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
update_platformworkloadidentityprovider().configuration(&configuration).workload_identity_provider_id(..).options(&options).call().await
```

### Return type

[**models::PlatformProvider**](PlatformProvider.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## update_webhook_endpoint

> models::WebhookEndpointBody update_webhook_endpoint(webhook_endpoint_id, public_update_endpoint_body, options)
Update Webhook Endpoint

Updates a webhook endpoint for the authenticated project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**webhook_endpoint_id** | **String** | The ID of the webhook endpoint to update. | [required] |
**public_update_endpoint_body** | Option<[**PublicUpdateEndpointBody**](PublicUpdateEndpointBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
update_webhook_endpoint().configuration(&configuration).webhook_endpoint_id(..).options(&options).call().await
```

### Return type

[**models::WebhookEndpointBody**](WebhookEndpointBody.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## updateahealthalertrule

> models::HealthAlertRuleResource updateahealthalertrule(alert_rule_id, update_health_alert_rule_body, options)
Update a health alert rule

Update an organization-owned health alert rule using its current version. Omitted fields are preserved.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**alert_rule_id** | **String** |  | [required] |
**update_health_alert_rule_body** | Option<[**UpdateHealthAlertRuleBody**](UpdateHealthAlertRuleBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
updateahealthalertrule().configuration(&configuration).alert_rule_id(..).options(&options).call().await
```

### Return type

[**models::HealthAlertRuleResource**](HealthAlertRuleResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## updateaprojecthealthalertrule

> models::HealthAlertRuleResource updateaprojecthealthalertrule(alert_rule_id, project_id, update_health_alert_rule_body, options)
Update a project health alert rule

Update a project-owned health alert rule using its current version. Omitted fields are preserved.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**alert_rule_id** | **String** |  | [required] |
**project_id** | **String** |  | [required] |
**update_health_alert_rule_body** | Option<[**UpdateHealthAlertRuleBody**](UpdateHealthAlertRuleBody.md)> |  |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
updateaprojecthealthalertrule().configuration(&configuration).alert_rule_id(..).project_id(..).options(&options).call().await
```

### Return type

[**models::HealthAlertRuleResource**](HealthAlertRuleResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## updateorganization_ap_ikeysettings

> models::OrganizationApiKeySettingsResource updateorganization_ap_ikeysettings(update_organization_api_key_settings_body, options)
Update organization API key settings

Update which project-attached keys can be created. Requires organization.read and organization.write. Omitted key types retain their current policy.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**update_organization_api_key_settings_body** | [**UpdateOrganizationApiKeySettingsBody**](UpdateOrganizationApiKeySettingsBody.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
updateorganization_ap_ikeysettings().configuration(&configuration).update_organization_api_key_settings_body(..).options(&options).call().await
```

### Return type

[**models::OrganizationApiKeySettingsResource**](OrganizationApiKeySettingsResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## updateorganizationservicetiersettings

> models::OrganizationServiceTierSettingsResource updateorganizationservicetiersettings(update_organization_service_tier_settings_body, options)
Update organization service tier settings

Choose which service tiers requests in this organization can use. Requires organization.read and organization.write. See [`service_tier` in the Responses API](https://developers.openai.com/api/reference/resources/responses/methods/create).

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**update_organization_service_tier_settings_body** | [**UpdateOrganizationServiceTierSettingsBody**](UpdateOrganizationServiceTierSettingsBody.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
updateorganizationservicetiersettings().configuration(&configuration).update_organization_service_tier_settings_body(..).options(&options).call().await
```

### Return type

[**models::OrganizationServiceTierSettingsResource**](OrganizationServiceTierSettingsResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## updateorganizationspendlimit

> models::OrganizationSpendLimitResource updateorganizationspendlimit(update_organization_spend_limit_body, options)
Update organization spend limit

Create or replace the organization's hard spend limit.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**update_organization_spend_limit_body** | [**UpdateOrganizationSpendLimitBody**](UpdateOrganizationSpendLimitBody.md) | Parameters for the hard spend limit you want to create or replace. | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
updateorganizationspendlimit().configuration(&configuration).update_organization_spend_limit_body(..).options(&options).call().await
```

### Return type

[**models::OrganizationSpendLimitResource**](OrganizationSpendLimitResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## updateorganizationtextwatermarkingsettings

> models::OrganizationTextWatermarkingResource updateorganizationtextwatermarkingsettings(update_organization_text_watermarking_body, options)
Update organization text watermarking settings

Replace the organization's default text watermarking model selection. The bare model ID covers every `service_tier` except `ultrafast`, including `default`, `flex`, `fast`, and `priority`. For `auto`, the resolved tier determines the selection. To enable both regular and ultrafast requests where supported, send `{\"enabled_model_ids\": [\"gpt-6.2-sol\", \"gpt-6.2-sol (ultrafast)\"]}`. Use the suffix only in watermarking settings. Keep the bare model ID in generation requests. Available only to organizations enabled for text watermarking. Otherwise, returns HTTP 403 with code text_watermarking_unavailable, even with a valid Admin API key.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**update_organization_text_watermarking_body** | [**UpdateOrganizationTextWatermarkingBody**](UpdateOrganizationTextWatermarkingBody.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
updateorganizationtextwatermarkingsettings().configuration(&configuration).update_organization_text_watermarking_body(..).options(&options).call().await
```

### Return type

[**models::OrganizationTextWatermarkingResource**](OrganizationTextWatermarkingResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## updateprojectservicetiersettings

> models::ProjectServiceTierSettingsResource updateprojectservicetiersettings(project_id, update_project_service_tier_settings_body, options)
Update project service tier settings

Update the default or enabled service tiers atomically. Supply at least one field. Omitted fields keep their current values.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**project_id** | **String** | The ID of the project | [required] |
**update_project_service_tier_settings_body** | [**UpdateProjectServiceTierSettingsBody**](UpdateProjectServiceTierSettingsBody.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
updateprojectservicetiersettings().configuration(&configuration).project_id(..).update_project_service_tier_settings_body(..).options(&options).call().await
```

### Return type

[**models::ProjectServiceTierSettingsResource**](ProjectServiceTierSettingsResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## updateprojectspendlimit

> models::ProjectSpendLimitResource updateprojectspendlimit(project_id, update_project_spend_limit_body, options)
Update project spend limit

Create or replace a project's hard spend limit.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**project_id** | **String** | The ID of the project whose hard spend limit is being managed. | [required] |
**update_project_spend_limit_body** | [**UpdateProjectSpendLimitBody**](UpdateProjectSpendLimitBody.md) | Parameters for the hard spend limit you want to create or replace. | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
updateprojectspendlimit().configuration(&configuration).project_id(..).update_project_spend_limit_body(..).options(&options).call().await
```

### Return type

[**models::ProjectSpendLimitResource**](ProjectSpendLimitResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## updateprojecttextwatermarkingsettings

> models::ProjectTextWatermarkingResource updateprojecttextwatermarkingsettings(project_id, update_project_text_watermarking_body, options)
Update project text watermarking settings

Replace a project's text watermarking selection or restore the organization default. The bare model ID covers every `service_tier` except `ultrafast`, including `default`, `flex`, `fast`, and `priority`. For `auto`, the resolved tier determines the selection. To enable both regular and ultrafast requests where supported, send `{\"enabled_model_ids\": [\"gpt-6.2-sol\", \"gpt-6.2-sol (ultrafast)\"]}`. Use the suffix only in watermarking settings. Keep the bare model ID in generation requests. An empty object reads the current settings without changing them. If the project cannot see all selected fine-tuned models, the read fails with HTTP 409 and `error.code` set to `text_watermarking_selection_incomplete`. Restore access to read the full list. The saved selection stays intact. A concurrent write can also return HTTP 409 with a null error code. In that case, read the latest settings and retry. Available only to organizations enabled for text watermarking. Otherwise, returns HTTP 403 with code text_watermarking_unavailable, even with a valid Admin API key.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**project_id** | **String** |  | [required] |
**update_project_text_watermarking_body** | [**UpdateProjectTextWatermarkingBody**](UpdateProjectTextWatermarkingBody.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
updateprojecttextwatermarkingsettings().configuration(&configuration).project_id(..).update_project_text_watermarking_body(..).options(&options).call().await
```

### Return type

[**models::ProjectTextWatermarkingResource**](ProjectTextWatermarkingResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## validateanexternalkeyconfigfortheuser_quote_sorganization

> models::ValidateExternalKeyResource validateanexternalkeyconfigfortheuser_quote_sorganization(external_key_id, options)
Validate an external key config for the user's organization

Validate an external key config for the user's organization

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**external_key_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
validateanexternalkeyconfigfortheuser_quote_sorganization().configuration(&configuration).external_key_id(..).options(&options).call().await
```

### Return type

[**models::ValidateExternalKeyResource**](ValidateExternalKeyResource.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## validateanexternalstorageconfiguration

> models::ExternalStorageResponse validateanexternalstorageconfiguration(external_storage_id, options)
Validate an external storage configuration

Validate one customer-managed external storage configuration.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**external_storage_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
validateanexternalstorageconfiguration().configuration(&configuration).external_storage_id(..).options(&options).call().await
```

### Return type

[**models::ExternalStorageResponse**](ExternalStorageResponse.md)

### Authorization

[AdminApiKeyAuth](../README.md#AdminApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


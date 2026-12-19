# AgentEnvironmentResourceOpenaiHosted

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | **Type** | The type of the object. Always `openai_hosted`.  Defaults to `\"openai_hosted\"`. (enum: openai_hosted) | 
**container_size** | Option<[**models::ContainerSizeResource**](ContainerSizeResource.md)> | The CPU and memory tier, or null to use the project default. | 
**packages** | [**models::EnvironmentPackagesResource**](EnvironmentPackagesResource.md) |  | 
**network** | Option<[**models::NetworkPolicyResource**](NetworkPolicyResource.md)> | Network access after setup, or null to use the session default. | 
**desktop** | Option<[**models::DesktopResource**](DesktopResource.md)> | Desktop provisioning, when configured. | 
**skills** | Option<[**Vec<models::AgentEnvironmentSkillResource>**](AgentEnvironmentSkillResource.md)> | Skill references in order, or null if any skill uses a private inline archive. | [optional]
**setup_commands** | Option<[**Vec<models::SetupCommandResource>**](SetupCommandResource.md)> | All setup commands for an agent published by OpenAI, or null for a project agent. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



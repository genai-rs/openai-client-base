# CreateFineTuningJobRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**model** | **String** | The base model of a historical or restricted-access fine-tuning job. Self-serve training ended on December 15, 2026. See the [fine-tuning timeline](https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning).  | 
**training_file** | **String** | The ID of an uploaded file that contains training data.  See [upload file](https://developers.openai.com/api/reference/resources/files/methods/create) for how to upload a file.  Your dataset must be formatted as a JSONL file. Additionally, you must upload your file with the purpose `fine-tune`.  The contents of the file should differ depending on if the model uses the [chat](https://developers.openai.com/api/docs/guides/supervised-fine-tuning#formatting-your-data), [completions](https://developers.openai.com/api/docs/guides/supervised-fine-tuning#formatting-your-data) format, or if the fine-tuning method uses the [preference](https://developers.openai.com/api/docs/guides/direct-preference-optimization) format.  See the [fine-tuning guide](https://developers.openai.com/api/docs/guides/model-optimization) for more details.  | 
**hyperparameters** | Option<[**models::CreateFineTuningJobRequestHyperparameters**](CreateFineTuningJobRequestHyperparameters.md)> |  | [optional]
**suffix** | Option<**String**> | A string of up to 64 characters that will be added to your fine-tuned model name.  For example, a `suffix` of \"custom-model-name\" would produce a model name like `ft:gpt-4.1-mini-2025-04-14:openai:custom-model-name:7p4lURel`.  Defaults to `null`. | [optional]
**validation_file** | Option<**String**> | The ID of an uploaded file that contains validation data.  If you provide this file, the data is used to generate validation metrics periodically during fine-tuning. These metrics can be viewed in the fine-tuning results file. The same data should not be present in both train and validation files.  Your dataset must be formatted as a JSONL file. You must upload your file with the purpose `fine-tune`.  See the [fine-tuning guide](https://developers.openai.com/api/docs/guides/model-optimization) for more details.  | [optional]
**integrations** | Option<[**Vec<models::CreateFineTuningJobRequestIntegrationsInner>**](CreateFineTuningJobRequestIntegrationsInner.md)> | A list of integrations to enable for your fine-tuning job. | [optional]
**seed** | Option<**i64**> | The seed controls the reproducibility of the job. Passing in the same seed and job parameters should produce the same results, but may differ in rare cases. If a seed is not specified, one will be generated for you.  | [optional]
**method** | Option<[**models::FineTuneMethod**](FineTuneMethod.md)> |  | [optional]
**metadata** | Option<**std::collections::HashMap<String, String>**> | Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format.  Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ImageEditCompletedEvent

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**model** | Option<**String**> | The model used to generate the image. The API may return a dated snapshot in place of the requested alias or the endpoint’s default model ID. | [optional]
**safety_identifier** | Option<**String**> | The effective safety identifier used for safety monitoring and abuse detection. This is the non-empty `safety_identifier` from the request, or the deprecated `user` value when `safety_identifier` is omitted, null, or empty. | [optional]
**r#type** | **Type** | The type of the event. Always `image_edit.completed`.  (enum: image_edit.completed) | 
**b64_json** | **String** | Base64-encoded final edited image data, suitable for rendering as an image.  | 
**created_at** | **jiff::Timestamp** | The Unix timestamp when the event was created.  | 
**size** | [**models::ImageEditCompletedEventSize**](ImageEditCompletedEventSize.md) |  | 
**quality** | **Quality** | The quality setting for the edited image.  (enum: low, medium, high, xhigh, max, auto) | 
**background** | **Background** | The background setting for the edited image.  (enum: transparent, opaque, auto) | 
**output_format** | **OutputFormat** | The output format for the edited image.  (enum: png, webp, jpeg) | 
**usage** | [**models::ImagesUsage**](ImagesUsage.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



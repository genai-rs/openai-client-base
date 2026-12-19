# EditImageBodyJsonParam

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**frame_count** | Option<**i64**> | Number of frames for GIF output. Accepts integers from 2 through 16. Defaults to 9 when omitted. Only supported with output_format=gif. The requested size must satisfy the selected model's GIF size limits. GIF output does not support streaming, partial images, masks, or custom output compression. Requires access to the GIF preview for the selected model. | [optional]
**frame_duration_ms** | Option<**i64**> | Requested delay per GIF frame, in milliseconds. Defaults to 200 when omitted. GIF output rounds to the nearest 10 ms and caps the encoded delay at 655,350 ms per frame. Only supported with output_format=gif. | [optional]
**complexity** | Option<[**models::Complexity**](Complexity.md)> |  | [optional]
**model** | Option<**String**> | Use `gpt-image-2.6-flare` for quick iterations or `gpt-image-2.6-sunburst` for fine detail. The default for a new edit is `gpt-image-2.6-sunburst`. With `previous_request_id`, the default is the model from the stored edit.  | [optional]
**images** | Option<[**Vec<models::ImageRefParam>**](ImageRefParam.md)> | The images to edit. This field is required unless you continue a stored edit with `previous_request_id`. For a standard edit, you can provide up to 16 images as URLs, base64 data URLs, or file IDs.  | [optional]
**previous_request_id** | Option<**String**> | To continue a stored edit in the same project, use the value of its `x-request-id` response header. Send a new `prompt` in a JSON request. Omit `images` to reuse the stored images. Your organization must have access to stored edits. If Zero Data Retention (ZDR) applies to your organization or project, the API ignores `previous_request_id` and requires `images`. | [optional]
**store** | Option<**bool**> | Set `store` to `true` to save this JSON edit for use with `previous_request_id`.  When stored edits are enabled, the API saves eligible first edits on `gpt-image-2.6-sunburst` and edits with `previous_request_id` by default. Set `store` to `false` to skip saving this edit. Request IDs in a sequence expire 30 days after the first saved edit.  If Zero Data Retention (ZDR) applies to your organization or project, the API ignores `store` and does not save the edit. | [optional]
**encrypted_edit_state** | Option<**String**> | To help preserve details, send the latest image and its edit state unchanged. Put that image first. | [optional]
**mask** | Option<[**models::ImageRefParam**](ImageRefParam.md)> |  | [optional]
**markup** | Option<[**models::ImageRefParam**](ImageRefParam.md)> |  | [optional]
**prompt** | **String** | A text description of the desired image edit. | 
**n** | Option<**i64**> | The number of edited images to generate.  Defaults to `1`. | [optional]
**quality** | Option<**Quality**> | Output quality defaults to `auto`. Choose `low`, `medium`, or `high`. GPT Image 2.6 and 2.5 Sunburst and Flare also support `xhigh` and `max`.  Defaults to `\"auto\"`. (enum: low, medium, high, xhigh, max, auto) | [optional]
**input_fidelity** | Option<**InputFidelity**> | Legacy control for matching the style and features of input images. Omit it for GPT Image 2 and later.  (enum: high, low) | [optional]
**size** | Option<[**models::EditImageBodyJsonParamSize**](EditImageBodyJsonParamSize.md)> |  | [optional]
**safety_identifier** | Option<**String**> | A stable identifier for an end user in your organization, used for safety monitoring and abuse detection. Hash a username or email address to avoid sending identifying information. A non-empty value takes precedence over the deprecated `user` parameter. If omitted, null, or empty, the API uses `user` when available. [Learn more](https://developers.openai.com/api/docs/guides/safety-best-practices#implement-safety-identifiers). | [optional]
**user** | Option<**String**> | Deprecated: use `safety_identifier` instead. This parameter remains accepted for backward compatibility and is used when `safety_identifier` is omitted, null, or empty. [Learn more](https://developers.openai.com/api/docs/guides/safety-best-practices#implement-safety-identifiers). | [optional]
**output_format** | Option<[**models::ImagesApiOutputFormat**](ImagesApiOutputFormat.md)> | Output image format. Supported for GPT image models. SVG output requires a supported image model and project access.  Defaults to `\"png\"`. | [optional]
**svg** | Option<[**models::SvgParam**](SvgParam.md)> | Selects the author model and reasoning effort for `output_format=svg`. Supply `svg.model` when SVG model selection is enabled. Otherwise, omit this object. SVG output requires `n=1` and cannot use streaming, partial images, or output compression. | [optional]
**output_compression** | Option<**i64**> | Compression level for `jpeg` or `webp` output. | [optional]
**moderation** | Option<**Moderation**> | Moderation level for GPT image models.  Defaults to `\"auto\"`. (enum: low, auto) | [optional]
**background** | Option<**Background**> | Choose `auto` (default), `opaque` or `transparent`. For transparent backgrounds, use a supported model such as GPT Image 2.6 Sunburst or Flare and set `output_format` to `png` or `webp`.  Defaults to `\"auto\"`. (enum: transparent, opaque, auto) | [optional]
**stream** | Option<**bool**> | Stream partial image results as events.  Defaults to `false`. | [optional]
**partial_images** | Option<**i64**> | The number of partial images to generate. This parameter is used for streaming responses that return partial images. Value must be between 0 and 3. When set to 0, the response will be a single image sent in one streaming event.  Note that the final image may be sent before the full number of partial images are generated if the full image is generated more quickly.  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



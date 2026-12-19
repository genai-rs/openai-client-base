# BetaWebSearchImageResult

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**r#type** | **Type** | The result type. Always `image_result`.  Defaults to `\"image_result\"`. (enum: image_result) | 
**image_url** | **String** | The canonical image URL for the result. | 
**thumbnail_url** | Option<**String**> | An optional thumbnail URL for the image result. | 
**source_website_url** | **String** | The source website that published the image. | 
**caption** | Option<**String**> | An optional caption describing the image result. | 
**image_width** | Option<**i64**> | Indexed original image width in pixels, when available. May differ from the current asset. | [optional]
**image_height** | Option<**i64**> | Indexed original image height in pixels, when available. May differ from the current asset. | [optional]
**thumbnail_width** | Option<**i64**> | Indexed thumbnail width in pixels, when available. May differ from the current asset. | [optional]
**thumbnail_height** | Option<**i64**> | Indexed thumbnail height in pixels, when available. May differ from the current asset. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



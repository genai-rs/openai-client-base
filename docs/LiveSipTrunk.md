# LiveSipTrunk

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider_url** | **String** | Provider endpoint in the form `sips:host[:port][;transport=tcp]`. The default port is 5061. IPv6 addresses must be bracketed. TLS signaling is required; plaintext SIP is not supported. Do not include userinfo, a path, URI headers, or other URI parameters. Local hostnames and literal private, loopback, link-local, unspecified, multicast, and broadcast IP addresses are rejected. | 
**auth** | [**models::LiveSipTrunkAuth**](LiveSipTrunkAuth.md) |  | 
**caller_number** | **String** | Caller phone number in E.164 format to use in the SIP From header. | 
**audio_codec_preferences** | Option<**HashSet<String>**> | Audio codec profiles to offer to the SIP provider, most preferred first. Names are case-insensitive and each profile may appear only once. Omit this field to offer all profiles in the order shown.  - `opus` offers Opus as `opus/48000/2` (48 kHz RTP clock, 2 channels). - `PCMU` offers G.711 μ-law as `PCMU/8000` (8 kHz RTP clock, 1 channel). - `PCMA` offers G.711 A-law as `PCMA/8000` (8 kHz RTP clock, 1 channel). - `AMR-WB` offers octet-aligned AMR-WB, mode 2 at 12.65 kbit/s as `AMR-WB/16000` (16 kHz RTP clock, 1 channel). SDP format parameters are `max-red=0;mode-change-capability=2;mode-set=2;octet-align=1`. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



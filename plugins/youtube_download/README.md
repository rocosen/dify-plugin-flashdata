# YouTube Download

Start an asynchronous job to deliver YouTube video or audio to your own S3 or other supported cloud storage. Save the job ID, then use Get Job and Get Job Results to read progress and the upload manifest. FlashData bills by delivered bytes; customer storage is required. Managed cloud delivery infrastructure with zero proxy maintenance — **Get Job Results** returns structured **JSON** (default) or LLM-ready **Markdown**.

[Start free trial (no credit card required)](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task) · [API documentation](https://flashdata.dev/docs/sources/youtube_download?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task) · [Pricing](https://flashdata.dev/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task) · [Hosted MCP](https://flashdata.dev/mcp?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task)

## Setup

1. Create a free FlashData account at [flashdata.dev](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task) and start with a **free trial (no credit card required)** to generate an API key.
2. In Dify **1.17.1+**, install [YouTube Download](https://marketplace.dify.ai/plugin/flashdata-dev/youtube_download) by **flashdata-dev**.
3. Open this plugin's provider settings and enter your FlashData API key with access to `youtube_download`. Key validation is free and uses zero query credits; no separate Google or YouTube API key is needed.
4. Import the example workflow below or add the tool node to an existing workflow/agent, then select your FlashData credential.

Configure **Download storage JSON** in provider credentials before submitting. For your own S3 bucket, the shape is:

```json
{"storage_type":"s3","storage_url":"your-bucket-name","region":"us-east-1","access_key":"YOUR_STORAGE_ACCESS_KEY","secret_key":"YOUR_STORAGE_SECRET_KEY","object_prefix":"dify-videos"}
```

The credential is kept out of LLM tool arguments and exported workflows. Other providers use the fields in the API documentation.

[Get Job workflow](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_download/get_job.yml) · [Get Job Results workflow](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_download/get_job_results.yml)

JSON results expire after 24 hours; media retention follows your storage settings. Downloads reserve credits at admission and bill by actual delivered bytes.

## Deliver YouTube video or audio to your cloud storage

[Example workflow](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_download/youtube_download.yml): **Start → YouTube Download → End**. Select your credential, then supply the Start input.

In the example workflow, enter `video_id` in **Start**. Configure the other fields shown below in the tool node; you can also bind them to Start variables in your own workflow.

| Field | Where to set it | Example | Meaning |
| --- | --- | --- | --- |
| `video_id` | Start input | `dQw4w9WgXcQ` | YouTube video ID or supported YouTube video URL. |
| `download_type` | Tool node setting | `audio_video` | audio_video delivers video with audio; audio requests audio only. |
| `video_quality` | Tool node setting | `<=720` | Upper bound for requested video quality. |
| `upload_metadata` | Tool node setting | `false` | Whether to upload accompanying metadata to your storage. |

## Read progress and use the delivered file

The Download tool emits `text` (a JSON string) and `json` (Dify's array of JSON messages). Its example maps `json` to the End variable **receipt**. Save `receipt[0].id` as the job ID.

1. Import the **Get Job** workflow linked above, select this plugin's credential and enter that ID in Start's `job_id` field. Its End variable is `results`; inspect the first message object for job status. Repeat this read while pending or processing.
2. Once completed, import **Get Job Results**, select the credential and enter the same `job_id`. Its End variable **results** contains the JSON message array. The full path to the upload manifest is `results[0].output.results[0]`.
3. Pass the manifest's `file_url` to a step that can access your storage, or retain `file_size`, `downloaded_bytes`, `md5` and `output_format` in a delivery record when present. A private URL needs storage authorization.

Do not rerun Download to poll: that submits another download job. In **Get Job Results**, set `response_format` to `markdown` for a concise Markdown summary or keep `json` (default) for the structured upload manifest.

## Pricing, connection and limits

- **Free to install** under the MIT license; Dify hosting and LLM model usage are separate.
- **Free trial**: Start with a free trial (no credit card required) using shared trial credits across Google Search, YouTube Data and YouTube Download.
- **Usage rates**: Pay-as-you-go with **$0/mo base** (or optional monthly plans from $49/mo), billed by actual delivered bytes starting **from $0.04 / GB ($40 / TB)**. See current [FlashData pricing](https://flashdata.dev/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task).
- **Connection requirements**: Requires outbound HTTPS network access to FlashData API endpoints `https://api.flashdata.dev` and `https://data.flashdata.dev`. Completed job JSON in `json` mode is read from the trusted result-storage origin returned by API access; the API key is not forwarded to it.
- **Reliability and safety**: Inputs are validated locally before submission, and credit-billed POST submissions are never retried automatically. After a network timeout, check FlashData Jobs before resubmitting. Errors clearly distinguish rejected credentials (401), insufficient credits (402), source access (403) and rate limits (429). JSON responses are limited to 20 MiB.

## Source and support

- [Source repository](https://github.com/rocosen/dify-plugin-flashdata) · [Privacy policy](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_download/PRIVACY.md) · [Validation and release notes](https://github.com/rocosen/dify-plugin-flashdata/tree/main/docs)
- Need all 15 Google Search & YouTube tools in Claude Code, Cursor or Windsurf? Connect to FlashData's hosted Remote MCP endpoint (`https://data.flashdata.dev/mcp`).
- Support: **support@flashdata.dev** (keep API keys and storage credentials out of support requests).

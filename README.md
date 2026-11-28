# Google Search & YouTube Tools

**Looking for a dedicated single-purpose plugin?** [Browse the 15 independent Google and YouTube plugins](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/README.md), each with its own package, service icon, provider identity, task guide and workflow. This unified bundle gives you all **15 Google Search & YouTube source tools** plus two asynchronous job readers under a single Dify Marketplace install.

Search Google, monitor news, find local places, retrieve timestamped YouTube transcripts, inspect channels or deliver YouTube video and audio to your own cloud storage — powered by FlashData's managed data infrastructure with zero proxy maintenance or fragile HTML parsers. Every query tool returns structured **JSON** (default) or LLM-ready **Markdown** (`response_format=markdown`).

[Start free trial (no credit card required)](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=plugin-setup) · [Pricing](https://flashdata.dev/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=plugin-pricing) · [Hosted MCP](https://flashdata.dev/mcp?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=plugin-setup) · [Source code](https://github.com/rocosen/dify-plugin-flashdata) · [Workflow examples](https://github.com/rocosen/dify-plugin-flashdata/tree/main/examples)

## Choose a tool

| Tool / task | Input | JSON Output (`json` default) |
| --- | --- | --- |
| [Google Search](https://flashdata.dev/docs/sources/google_search?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=google_search-workflow) — Search Google and export structured web results | `query` | `results[0].organic` |
| [Google News](https://flashdata.dev/docs/sources/google_news?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=google_news-workflow) — Track a topic in Google News | `query` | `results[0].news` |
| [Google Images](https://flashdata.dev/docs/sources/google_images?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=google_images-workflow) — Find images and their source pages | `query` | `results[0].images` |
| [Google Shopping](https://flashdata.dev/docs/sources/google_shopping?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=google_shopping-workflow) — Compare product listings and merchants | `query` | `results[0].shopping` |
| [Google Video Search](https://flashdata.dev/docs/sources/google_videos?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=google_videos-workflow) — Find video results across websites | `query` | `results[0].videos` |
| [Google Places](https://flashdata.dev/docs/sources/google_places?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=google_places-workflow) — Find local businesses and places | `query` | `results[0].places` |
| [YouTube Search](https://flashdata.dev/docs/sources/youtube_search?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_search-workflow) — Discover YouTube videos by keyword | `query` | `results[0].results` |
| [YouTube Extended Search](https://flashdata.dev/docs/sources/youtube_search_extended?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_search_extended-workflow) — Collect up to 700 YouTube search results | `query` | `results[0].results` |
| [YouTube Video Metadata](https://flashdata.dev/docs/sources/youtube_metadata?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_metadata-workflow) — Read YouTube metadata and chapters | `video_id` | `results[0]` |
| [YouTube Transcript](https://flashdata.dev/docs/sources/youtube_transcript?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_transcript-workflow) — Retrieve timestamped YouTube transcripts | `video_id` | `results[0].segments` and `fullText` |
| [YouTube Captions](https://flashdata.dev/docs/sources/youtube_captions?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_captions-workflow) — Retrieve uploader-provided YouTube captions | `video_id` | `results[0].segments` and `fullText` |
| [YouTube License Metadata](https://flashdata.dev/docs/sources/youtube_trainability?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_trainability-workflow) — Inspect YouTube Creative Commons license labels | `video_id` | `results[0]` license classification |
| [YouTube Channel Data](https://flashdata.dev/docs/sources/youtube_channel?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_channel-workflow) — Read channel data and recent videos | `handle` | `results[0]` and its `videos[]` |
| [YouTube Autocomplete](https://flashdata.dev/docs/sources/youtube_suggestions?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_suggestions-workflow) — Explore YouTube search suggestions | `query` | `results[0]`, an array of strings |
| [YouTube Download](https://flashdata.dev/docs/sources/youtube_download?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-workflow) — Deliver YouTube video or audio to your cloud storage | `video_id` | submission `id`, then `output.results[0]` from Get Job Results |

In default `json` mode, Dify wraps the FlashData response in the tool's `json` message array (`results[0].results[0].organic` for Google Search) and also emits JSON in `text`. Set `response_format` to `markdown` on any realtime tool or **Get Job Results** to emit concise LLM-ready Markdown directly in `text` via `X-Respond-With: markdown`, while still preserving metadata in `json`.

**Get Job** reads an existing job's status. **Get Job Results** retrieves its completed result (JSON or Markdown) without submitting another query.

## Setup

1. Create a free FlashData account at [flashdata.dev](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=plugin-setup) and start with a **free trial (no credit card required)** to generate an API key.
2. In Dify **1.17.1+**, install [Google Search & YouTube Tools](https://marketplace.dify.ai/plugin/flashdata-dev/flashdata) by **flashdata-dev**. For a single dedicated tool, choose its [independent plugin](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/README.md).
3. Enter your FlashData API key in provider settings. Validation is free and uses zero credits; no separate Google or YouTube key is needed. Leave **Download storage JSON** empty unless downloading media.
4. Import a [workflow](https://github.com/rocosen/dify-plugin-flashdata/blob/main/examples/README.md), select your credential in its tool node and supply the Start input.

## Deliver YouTube video or audio to your storage

In provider settings, put your storage configuration in **Download storage JSON**. This optional secret credential is used only by YouTube Download; it is never an LLM tool argument or embedded in exported workflow YAML.

```json
{
  "storage_type": "s3",
  "storage_url": "your-bucket-name",
  "region": "us-east-1",
  "access_key": "YOUR_STORAGE_ACCESS_KEY",
  "secret_key": "YOUR_STORAGE_SECRET_KEY",
  "object_prefix": "dify-videos"
}
```

`storage_url` is the bucket/container name, not an object URL. S3-compatible destinations also need `endpoint_url`. Azure uses `account_name` and a container `sas_token` with write permission; GCS uses a `service_account` object. See the [full storage contract](https://flashdata.dev/docs/sources/youtube_download?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=download-storage) for all supported providers.

1. Import the **YouTube Download** workflow and submit a video once (`audio_video`, `video` or `audio`).
2. Save the returned `id`. Run **Get Job** with that ID to check progress; do not rerun the download node to poll.
3. When completed, run **Get Job Results** with the same ID (`json` or `markdown` format) to read `output.results[0]` (`file_url`, `file_size`, etc.).

## Pricing, connection and limits

- **Free to install** under the MIT license; Dify hosting and LLM model usage are separate.
- **Free trial**: Start with a free trial (no credit card required) using shared credits across all 15 sources.
- **Usage rates**: Pay-as-you-go with **$0/mo base** (or optional monthly plans from $49/mo), with volume rates starting **from $0.40 / 1k** for Google Search, **from $0.20 / 1k** for YouTube Data and **from $0.04 / GB ($40 / TB)** for YouTube Download. See current [FlashData pricing](https://flashdata.dev/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=plugin-pricing).
- **Connection requirements**: Requires outbound HTTPS network access to `https://api.flashdata.dev` and `https://data.flashdata.dev`. Completed download JSON in `json` mode is fetched from the trusted result-storage origin returned by API access without forwarding the API key.
- **Reliability and boundaries**: Inputs are validated before submission. Errors distinguish 401/402/403/429 and credit-billed POSTs are never retried automatically. JSON responses are limited to 20 MiB. Transcript selects automatic captions by default; Captions selects uploader-provided tracks without silent fallback.

## Support

- [Privacy policy](https://github.com/rocosen/dify-plugin-flashdata/blob/main/PRIVACY.md) · [Security policy](https://github.com/rocosen/dify-plugin-flashdata/blob/main/SECURITY.md) · [MIT license](https://github.com/rocosen/dify-plugin-flashdata/blob/main/LICENSE) · [Validation notes](https://github.com/rocosen/dify-plugin-flashdata/tree/main/docs)
- Need hosted MCP for Claude Code, Cursor or Windsurf? Connect directly to `https://data.flashdata.dev/mcp` (22 tools, one API key).
- Contact **support@flashdata.dev** for account or security matters (never attach API keys or storage credentials).

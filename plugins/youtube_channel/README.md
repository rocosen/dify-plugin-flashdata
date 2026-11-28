# YouTube Channel Data

Look up a YouTube channel by @handle to get its profile and recent uploads. Use the returned video IDs for a channel comparison or recent-video list. Request 1–100 videos; available fields and the actual count vary. This is not a complete channel archive. Managed data infrastructure with zero proxy maintenance or fragile HTML parsers — returns structured **JSON** (default) or LLM-ready **Markdown**.

[Start free trial (no credit card required)](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_channel-task) · [API documentation](https://flashdata.dev/docs/sources/youtube_channel?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_channel-task) · [Pricing](https://flashdata.dev/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_channel-task) · [Hosted MCP](https://flashdata.dev/mcp?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_channel-task)

## Setup

1. Create a free FlashData account at [flashdata.dev](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_channel-task) and start with a **free trial (no credit card required)** to generate an API key.
2. In Dify **1.17.1+**, install [YouTube Channel Data](https://marketplace.dify.ai/plugin/flashdata-dev/youtube_channel) by **flashdata-dev**.
3. Open this plugin's provider settings and enter your FlashData API key with access to `youtube_channel`. Key validation is free and uses zero query credits; no separate Google or YouTube API key is needed.
4. Import the example workflow below or add the tool node to an existing workflow/agent, then select your FlashData credential.

## Read channel data and recent videos

[Example workflow](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_channel/youtube_channel.yml): **Start → YouTube Channel Data → End**. Select your credential, then supply the Start input.

In the example workflow, enter `handle` in **Start**. Configure the other fields shown below in the tool node; you can also bind them to Start variables in your own workflow.

| Field | Where to set it | Example | Meaning |
| --- | --- | --- | --- |
| `handle` | Start input | `@GoogleDevelopers` | Channel handle, including the @ prefix. |
| `video_limit` | Tool node setting | `10` | Requested number of recent channel videos. |

## Use the output

In default `json` mode, the tool returns `text` (a JSON string) and `json` (Dify's message array). The example maps `json` to End's **results**; the full output path is `results[0].results[0].videos`. The paths below refer to the API object inside that first message.

Read `results[0]` and its `videos[]`. Start from an @handle. Read channel identity and available subscriber information, then export recent videos with IDs, titles and durations. This is a recent-video snapshot, not a full channel archive.

### LLM-ready Markdown output (`response_format`)

Set `response_format` to `markdown` to request FlashData's native `X-Respond-With: markdown` format. In Markdown mode, `text` emits clean Markdown ready for LLM prompts and summarization nodes, while `json` still preserves `source`, `status`, `usage`, `created_at` and `content`. Leave `response_format` as `json` (default) to keep full structured fields and 100% compatibility with existing workflows.

## Pricing, connection and limits

- **Free to install** under the MIT license; Dify hosting and LLM model usage are separate.
- **Free trial**: Start with a free trial (no credit card required) using shared trial credits across Google Search, YouTube Data and YouTube Download.
- **Usage rates**: Pay-as-you-go with **$0/mo base** (or optional monthly plans from $49/mo), with YouTube Data volume rates starting **from $0.20 per 1,000 requests**. See current [FlashData pricing](https://flashdata.dev/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_channel-task).
- **Connection requirements**: Requires outbound HTTPS network access to FlashData API endpoints `https://api.flashdata.dev` and `https://data.flashdata.dev`.
- **Reliability and safety**: Inputs are validated locally before submission, and credit-billed POST submissions are never retried automatically. After a network timeout, check FlashData Jobs before resubmitting. Errors clearly distinguish rejected credentials (401), insufficient credits (402), source access (403) and rate limits (429). JSON responses are limited to 20 MiB.

## Source and support

- [Source repository](https://github.com/rocosen/dify-plugin-flashdata) · [Privacy policy](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_channel/PRIVACY.md) · [Validation and release notes](https://github.com/rocosen/dify-plugin-flashdata/tree/main/docs)
- Need all 15 Google Search & YouTube tools in Claude Code, Cursor or Windsurf? Connect to FlashData's hosted Remote MCP endpoint (`https://data.flashdata.dev/mcp`).
- Support: **support@flashdata.dev** (keep API keys and storage credentials out of support requests).

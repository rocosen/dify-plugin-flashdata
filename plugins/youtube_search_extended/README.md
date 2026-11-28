# YouTube Extended Search

Search YouTube for a larger video research set, with 1–700 requested results and the same filters as standard search. Export the returned videos into a research table. Extended Search has a separate FlashData price; actual results may be fewer. Managed data infrastructure with zero proxy maintenance or fragile HTML parsers — returns structured **JSON** (default) or LLM-ready **Markdown**.

[Start free trial (no credit card required)](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_search_extended-task) · [API documentation](https://flashdata.dev/docs/sources/youtube_search_extended?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_search_extended-task) · [Pricing](https://flashdata.dev/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_search_extended-task) · [Hosted MCP](https://flashdata.dev/mcp?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_search_extended-task)

## Setup

1. Create a free FlashData account at [flashdata.dev](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_search_extended-task) and start with a **free trial (no credit card required)** to generate an API key.
2. In Dify **1.17.1+**, install [YouTube Extended Search](https://marketplace.dify.ai/plugin/flashdata-dev/youtube_search_extended) by **flashdata-dev**.
3. Open this plugin's provider settings and enter your FlashData API key with access to `youtube_search_extended`. Key validation is free and uses zero query credits; no separate Google or YouTube API key is needed.
4. Import the example workflow below or add the tool node to an existing workflow/agent, then select your FlashData credential.

## Collect up to 700 YouTube search results

[Example workflow](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_search_extended/youtube_search_extended.yml): **Start → YouTube Extended Search → End**. Select your credential, then supply the Start input.

In the example workflow, enter `query` in **Start**. Configure the other fields shown below in the tool node; you can also bind them to Start variables in your own workflow.

| Field | Where to set it | Example | Meaning |
| --- | --- | --- | --- |
| `query` | Start input | `Dify workflows` | Topic or search phrase. |
| `max_results` | Tool node setting | `100` | Requested video count; the source limit and actual availability still apply. |
| `filters_json` | Tool node setting | `{"type":"video"}` | JSON object entered as text in the tool field; paste the inner object without the outer JSON string quotes. |

## Use the output

In default `json` mode, the tool returns `text` (a JSON string) and `json` (Dify's message array). The example maps `json` to End's **results**; the full output path is `results[0].results[0].results`. The paths below refer to the API object inside that first message.

Read `results[0].results`. Export one row per returned video and deduplicate by `videoId`. This source accepts up to 700 requested results and has a separate price from standard search; the actual count can be lower.

### LLM-ready Markdown output (`response_format`)

Set `response_format` to `markdown` to request FlashData's native `X-Respond-With: markdown` format. In Markdown mode, `text` emits clean Markdown ready for LLM prompts and summarization nodes, while `json` still preserves `source`, `status`, `usage`, `created_at` and `content`. Leave `response_format` as `json` (default) to keep full structured fields and 100% compatibility with existing workflows.

## Pricing, connection and limits

- **Free to install** under the MIT license; Dify hosting and LLM model usage are separate.
- **Free trial**: Start with a free trial (no credit card required) using shared trial credits across Google Search, YouTube Data and YouTube Download.
- **Usage rates**: Pay-as-you-go with **$0/mo base** (or optional monthly plans from $49/mo), with YouTube Data volume rates starting **from $0.20 per 1,000 requests**. See current [FlashData pricing](https://flashdata.dev/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_search_extended-task).
- **Connection requirements**: Requires outbound HTTPS network access to FlashData API endpoints `https://api.flashdata.dev` and `https://data.flashdata.dev`.
- **Reliability and safety**: Inputs are validated locally before submission, and credit-billed POST submissions are never retried automatically. After a network timeout, check FlashData Jobs before resubmitting. Errors clearly distinguish rejected credentials (401), insufficient credits (402), source access (403) and rate limits (429). JSON responses are limited to 20 MiB.

## Source and support

- [Source repository](https://github.com/rocosen/dify-plugin-flashdata) · [Privacy policy](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_search_extended/PRIVACY.md) · [Validation and release notes](https://github.com/rocosen/dify-plugin-flashdata/tree/main/docs)
- Need all 15 Google Search & YouTube tools in Claude Code, Cursor or Windsurf? Connect to FlashData's hosted Remote MCP endpoint (`https://data.flashdata.dev/mcp`).
- Support: **support@flashdata.dev** (keep API keys and storage credentials out of support requests).

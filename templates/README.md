# FlashData Ready-to-Use Dify Workflow Templates

Six production-ready Dify workflow templates wired directly to FlashData's live Dify Marketplace plugins under `flashdata-dev/*`. Every template ships with **zero hardcoded secrets**, `retry_enabled: false` (preventing duplicate credit usage), and zero hardcoded LLM provider dependencies so any Dify workspace can import and run it immediately with only a free FlashData trial API key.

[Start free trial (no credit card required)](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=templates-index) · [Pricing](https://flashdata.dev/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=templates-index) · [Hosted MCP](https://flashdata.dev/mcp?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=templates-index)

## Template Catalog

| # | Template File | Live Dify Marketplace Plugin(s) | Use Case |
| :-: | --- | --- | --- |
| 1 | [01-google-serp-seo-research-agent.yml](01-google-serp-seo-research-agent.yml) | `flashdata-dev/google_search` | Live Google SERP & competitor SEO brief with `gl`/`hl`/`tbs` filters |
| 2 | [02-daily-google-news-briefing-bot.yml](02-daily-google-news-briefing-bot.yml) | `flashdata-dev/google_news` | Daily or weekly industry news briefing with publisher links |
| 3 | [03-youtube-video-summarizer-thread-writer.yml](03-youtube-video-summarizer-thread-writer.yml) | `flashdata-dev/youtube_metadata` + `flashdata-dev/youtube_transcript` | Parallel metadata/chapters + timestamped transcript packet for summaries & threads |
| 4 | [04-youtube-viral-topic-keyword-explorer.yml](04-youtube-viral-topic-keyword-explorer.yml) | `flashdata-dev/youtube_suggestions` + `flashdata-dev/youtube_search` + `flashdata-dev/youtube_channel` | 3-way parallel autocomplete, top-viewed videos, and competitor channel research |
| 5 | [05-local-business-lead-finder-google-places.yml](05-local-business-lead-finder-google-places.yml) | `flashdata-dev/google_places` | Global local business & MEO lead shortlist (addresses, ratings, contacts) |
| 6 | [06-youtube-video-audio-cloud-archiver.yml](06-youtube-video-audio-cloud-archiver.yml) | `flashdata-dev/youtube_download` | Cloud-managed YouTube video/audio delivery to S3, GCS, Azure or R2 |

## How to Use (or Publish to Dify Template Marketplace `creators.dify.ai`)

1. Sign up at [flashdata.dev](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=templates-setup) and start with a **free trial (no credit card required)** to copy an API key.
2. In **Dify Studio**, install the required `flashdata-dev/*` plugin(s) from the Dify Marketplace and configure your FlashData API key (validation is free).
3. Click **Create App → Import DSL file** and import any `.yml` file from this directory.
4. Select your FlashData credential on each tool node and run the workflow once to verify output.
5. *(For publishing to Dify Template Marketplace)*: Click **Publish → Publish Update → Publish to Marketplace** in Dify Studio (with **Export secret values** turned OFF), or export `.ifpkg` and upload at [creators.dify.ai](https://creators.dify.ai).

## Pricing & Support

- All templates and plugins are **free to install under MIT**.
- **Free trial (no credit card required)** included for every developer and team.
- **Pay-as-you-go with `$0/mo` base** (or optional monthly plans from `$49/mo`), with volume rates starting **from `$0.40 / 1k`** (Google Search), **from `$0.20 / 1k`** (YouTube Data), and **from `$0.04 / GB`** (`$40 / TB`, YouTube Download).
- Support: **support@flashdata.dev**

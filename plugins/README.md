# Independent Google and YouTube plugins for Dify

Each row is a separate public Marketplace plugin with its own identity and package. A tool inside the original bundle does not count as a separate Marketplace entry. These 15 task plugins share tested source code but expose only their own task; YouTube Download includes its two job readers.

GitHub packages, submitted review requests, live Marketplace pages and search discovery are tracked separately. The original `flashdata-dev/flashdata` bundle remains compatible and is not counted among the 15 task entries.

| Plugin | Identity | Source/package version | Documentation / workflow |
| --- | --- | --- | --- |
| [Google Search](https://marketplace.dify.ai/plugin/flashdata-dev/google_search) | `flashdata-dev/google_search` | 0.1.7 | [Guide](google_search/README.md) · [Workflow](google_search/google_search.yml) |
| [Google News](https://marketplace.dify.ai/plugin/flashdata-dev/google_news) | `flashdata-dev/google_news` | 0.1.7 | [Guide](google_news/README.md) · [Workflow](google_news/google_news.yml) |
| [Google Images](https://marketplace.dify.ai/plugin/flashdata-dev/google_images) | `flashdata-dev/google_images` | 0.1.7 | [Guide](google_images/README.md) · [Workflow](google_images/google_images.yml) |
| [Google Shopping](https://marketplace.dify.ai/plugin/flashdata-dev/google_shopping) | `flashdata-dev/google_shopping` | 0.1.7 | [Guide](google_shopping/README.md) · [Workflow](google_shopping/google_shopping.yml) |
| [Google Video Search](https://marketplace.dify.ai/plugin/flashdata-dev/google_videos) | `flashdata-dev/google_videos` | 0.1.7 | [Guide](google_videos/README.md) · [Workflow](google_videos/google_videos.yml) |
| [Google Places](https://marketplace.dify.ai/plugin/flashdata-dev/google_places) | `flashdata-dev/google_places` | 0.1.7 | [Guide](google_places/README.md) · [Workflow](google_places/google_places.yml) |
| [YouTube Search](https://marketplace.dify.ai/plugin/flashdata-dev/youtube_search) | `flashdata-dev/youtube_search` | 0.1.7 | [Guide](youtube_search/README.md) · [Workflow](youtube_search/youtube_search.yml) |
| [YouTube Extended Search](https://marketplace.dify.ai/plugin/flashdata-dev/youtube_search_extended) | `flashdata-dev/youtube_search_extended` | 0.1.7 | [Guide](youtube_search_extended/README.md) · [Workflow](youtube_search_extended/youtube_search_extended.yml) |
| [YouTube Video Metadata](https://marketplace.dify.ai/plugin/flashdata-dev/youtube_metadata) | `flashdata-dev/youtube_metadata` | 0.1.7 | [Guide](youtube_metadata/README.md) · [Workflow](youtube_metadata/youtube_metadata.yml) |
| [YouTube Transcript](https://marketplace.dify.ai/plugin/flashdata-dev/youtube_transcript) | `flashdata-dev/youtube_transcript` | 0.1.7 | [Guide](youtube_transcript/README.md) · [Workflow](youtube_transcript/youtube_transcript.yml) |
| [YouTube Captions](https://marketplace.dify.ai/plugin/flashdata-dev/youtube_captions) | `flashdata-dev/youtube_captions` | 0.1.7 | [Guide](youtube_captions/README.md) · [Workflow](youtube_captions/youtube_captions.yml) |
| [YouTube License Metadata](https://marketplace.dify.ai/plugin/flashdata-dev/youtube_trainability) | `flashdata-dev/youtube_trainability` | 0.1.7 | [Guide](youtube_trainability/README.md) · [Workflow](youtube_trainability/youtube_trainability.yml) |
| [YouTube Channel Data](https://marketplace.dify.ai/plugin/flashdata-dev/youtube_channel) | `flashdata-dev/youtube_channel` | 0.1.7 | [Guide](youtube_channel/README.md) · [Workflow](youtube_channel/youtube_channel.yml) |
| [YouTube Autocomplete](https://marketplace.dify.ai/plugin/flashdata-dev/youtube_suggestions) | `flashdata-dev/youtube_suggestions` | 0.1.7 | [Guide](youtube_suggestions/README.md) · [Workflow](youtube_suggestions/youtube_suggestions.yml) |
| [YouTube Download](https://marketplace.dify.ai/plugin/flashdata-dev/youtube_download) | `flashdata-dev/youtube_download` | 0.1.7 | [Guide](youtube_download/README.md) · [Workflow](youtube_download/youtube_download.yml) |

## Build

From the repository root, using the existing Python 3.12 environment and official Dify CLI:

```sh
.venv/bin/python scripts/build_plugins.py --cli dify
```

Outputs are under `dist/task-plugins/`, including SHA256SUMS and packages.json. Use `--source google_news` to build one package into a separate `--output` directory. Each package is self-contained: the builder copies the shared runtime, selects only its source schema/tools, sets a unique manifest/provider identity, and includes its own README/privacy policy. No network download or generation step runs when users install a package.

`plugins/catalog.json` controls versions and display metadata. Edit each task's README/PRIVACY and workflow here; do not change a published version in place. Workflow examples point to the independent provider, not the aggregate provider. `scripts.build_plugins.workflow` can regenerate the initial workflow shape from the original examples.

## Publication status

Version **0.1.7** adds native LLM-ready Markdown output (`response_format=markdown` via FlashData's `X-Respond-With: markdown` header on all 14 realtime tools and **Get Job Results**, keeping `json` as the 100% backward-compatible default), complete **English / Simplified Chinese / Japanese** manifests, tool descriptions, and localized Marketplace READMEs (`readme/README_zh_Hans.md`, `readme/README_ja_JP.md`), expanded Marketplace category tags, and clear free-trial (no credit card required) & lowest-volume pricing guidance. The aggregate `flashdata-dev/flashdata` bundle is also updated to **0.2.7** with the same capabilities.

Previous version **0.1.6** introduced recognizable Google G and YouTube red play icons ([release record](../docs/content-icons-2026-11-17.md)).

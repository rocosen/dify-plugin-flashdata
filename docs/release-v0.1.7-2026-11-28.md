# Dify Marketplace Release v0.1.7 (15 Independent Plugins) & v0.2.7 (Unified Bundle) — 2026-11-28

## What changed

1. **LLM-ready Markdown output (`response_format`)**: Added optional `response_format` parameter (`json` default / `markdown`) across all 14 realtime Google Search & YouTube tools plus **Get Job Results**, wired to FlashData's native `X-Respond-With: markdown` header. In `markdown` mode, `text` returns clean Markdown directly while `json` retains full metadata. Existing workflows default to `json` with 100% backward compatibility.
2. **Trilingual Marketplace localization (`en_US`, `zh_Hans`, `ja_JP`)**: Completed English, Simplified Chinese and Japanese labels, card descriptions, provider credential help text, tool descriptions, and official `readme/README_zh_Hans.md` + `readme/README_ja_JP.md` files inside every `.difypkg`.
3. **Clear free-trial & pricing onboarding**: Replaced legacy `"Paid FlashData API"` copy with transparent onboarding: free to install under MIT, open free trial (no credit card required), `$0/mo` pay-as-you-go base (optional monthly plans from `$49/mo`), and lowest published volume rates (`from $0.40/1k` Google Search, `from $0.20/1k` YouTube Data, `from $0.04/GB` YouTube Download).
4. **Expanded Marketplace category tags & templates**: Added valid `ToolLabelEnum` tags (`news`, `image`, `business`, `travel`, `social`, `education`, `productivity`, `utilities`), added 6 ready-to-import workflow templates under `templates/`, and packaged two 1-click `.difybndl` suites for self-hosted/Studio local import.

## Validation

- **36 unit, SDK schema, Markdown response-format, isolated-staging, and trilingual guardrail tests passed** (`python -m unittest discover -s tests`).
- **Official Dify CLI v0.6.10** built all 16 `.difypkg` packages and 2 `.difybndl` suites.
- **Official `langgenius/dify-marketplace-toolkit` (`validate-difypkg.py --offline`)**: **0 blocking errors, 0 `readme_metadata` warnings, 0 `prohibited_financial_activity` warnings** across all 16 packages.

## Package SHA-256 checksums

| Package | Bytes | SHA-256 |
| --- | ---: | --- |
| `flashdata-0.2.7.difypkg` | 54,653 | `41f6bea654f4138cf8c9986fcc8a5e7e34f957f589244c5ce0b1ebed31953e9d` |
| `google_images-0.1.7.difypkg` | 21,755 | `80f979d72aafe59401f699fb8f1f67ec8d000ab3104fe0958f1301197199f354` |
| `google_news-0.1.7.difypkg` | 21,942 | `b3b29735aac535211002c90da033c816ebcf3aa90cc0abfcf191df6e481e705f` |
| `google_places-0.1.7.difypkg` | 21,933 | `917d89a47215467a47f085ce704893cbf2bf2c8d4825d031bea12b4a84a2459b` |
| `google_search-0.1.7.difypkg` | 22,129 | `ab15baabf2951f6ff8f1c186c3bddc2b913350dc5d3d6fe3134250f9e1522e36` |
| `google_shopping-0.1.7.difypkg` | 21,761 | `4950806ad21556ba1f230f7f65abc22323f0427dfc3bac14ecbfdf1d59800285` |
| `google_videos-0.1.7.difypkg` | 21,659 | `da69bc8c83ddd8ae1ae4d84d44c1ce59d28d91cca08162e42ac958f320bc780f` |
| `youtube_captions-0.1.7.difypkg` | 21,388 | `c53a8513da9ae2df5eb8a94417d17fa8152c9280452f0c536bf8f192f2d56689` |
| `youtube_channel-0.1.7.difypkg` | 21,257 | `f914caa36415b3b2a5a2d4e8c99006dbf4b317944f3d5ace362075c210e6252e` |
| `youtube_download-0.1.7.difypkg` | 27,250 | `3a594d43ff7a07e652827e5bd04d41643ebba6ae647b8948e0b1ab80b27a7a76` |
| `youtube_metadata-0.1.7.difypkg` | 21,302 | `3f22022d4c43fe8b78c4e862ef4d296192dc1d59d85172283a8d845484b36f18` |
| `youtube_search-0.1.7.difypkg` | 21,901 | `2bda2ceb97b4a0b3615c73baaa27841e10659e78bf00b3ed82a5be0fadba6b68` |
| `youtube_search_extended-0.1.7.difypkg` | 21,957 | `1be9af17549aab4a9522d22ca25cebb0dfe1b93048008aaf682db4a7f212f2a6` |
| `youtube_suggestions-0.1.7.difypkg` | 21,303 | `ecfecf80d2ffde268e31b17b9c9c7f981d1eda918997a5f01998b2833531181e` |
| `youtube_trainability-0.1.7.difypkg` | 21,185 | `8ef83c3e9909860c566436c624cabfc9a80f82e8e75695b7892b9e4997185021` |
| `youtube_transcript-0.1.7.difypkg` | 21,606 | `3ea70899f29e80dd4c0b812c20030389576c50eeb6ede6876e9bfed07765a5aa` |

## Local Bundle Suites (`.difybndl`, attached to GitHub Release)

| Bundle | Bytes | SHA-256 |
| --- | ---: | --- |
| `flashdata-google-search-suite-0.1.7.difybndl` | 125,203 | `c7df137123893a0079c3875831f177e3ee4cf71743cdad54b2075f60187bd08f` |
| `flashdata-youtube-suite-0.1.7.difybndl` | 189,057 | `08310e12cb2774fb036237c2a73c3a7b6a86dc76a600127a855f312b955c315f` |

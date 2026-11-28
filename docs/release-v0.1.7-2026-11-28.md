# FlashData Dify Plugins Release Notes (`0.1.7` / `0.2.7`, 2026-11-28)

## Summary of Changes
- Added optional `response_format` (`json` default / `markdown` via FlashData's native `X-Respond-With: markdown`) across all 14 realtime tools and `get_job_results` (100% backward compatible).
- Added complete trilingual localization (`en_US`, `zh_Hans`, `ja_JP`) across manifests, provider credentials, tool definitions, and official `readme/README_{zh_Hans,ja_JP}.md` files.
- Updated onboarding copy to highlight open free trial (`no credit card required`), `$0/mo` pay-as-you-go base (optional `$49/mo` monthly plans), and lowest published volume rates (`from $0.40/1k` Google Search, `from $0.20/1k` YouTube Data, `from $0.04/GB` YouTube Download).
- Preserved exact historical `meta.tags` (`['search']` / `['videos']` / `['search', 'videos']`) for Dify Marketplace R3 cross-version tag governance consistency.
- Added 6 ready-to-import Dify 0.7.0 workflow templates under `templates/` and 2 `.difybndl` suites.

## Validation
- Unit, SDK, Markdown, i18n, and isolated staging tests: **36 / 36 passed**.
- Official `dify-marketplace-toolkit` package validation: **16 / 16 packages passed with 0 blocking errors, 0 CVEs, 0 readme/financial warnings**.

## Package SHA-256 Checksums
```text
f48916dc894a541dea4bcbfff6aa936aa87e70202817d36484735457a29116c2  google_images-0.1.7.difypkg
33f41fbe4a716020c505dd0034e4fddc9de490188c011cddbfd6b2745f4f7cba  google_news-0.1.7.difypkg
1c045b7b7b9c12c9739e85bc48ed78bed215be4d0e3f07f13b07eaec454d2b8e  google_places-0.1.7.difypkg
fc1a3d1a52ee83f0c60dab6c81b1598b51ed63072a7683984fd2ef4b4b290191  google_search-0.1.7.difypkg
b0e87dc693222855be626611c4557663d2a678a8ba7616344125840d9c4941f8  google_shopping-0.1.7.difypkg
4dd3daea1bc45d87ff90921494c89ac3ca374890b1966b5ceccbd5272c09c161  google_videos-0.1.7.difypkg
b9a27d70e07e96a9070a89f7430fc64f5d56522fe4b9e1b83d79413f91d7dacc  youtube_captions-0.1.7.difypkg
9d32ca499d5f1e8519c0ac8cd08dc9729915447375ec81ef5aedc35fec2461fd  youtube_channel-0.1.7.difypkg
2f8b6c2ec9fa8f507353d08123ae01f301ca81930a6386d12096f97e86e8062e  youtube_download-0.1.7.difypkg
945719cf8fc3a86bcb9ca7103ee906f05f504826d65dfd1e3371486224064acb  youtube_metadata-0.1.7.difypkg
383a3f1e430bacf4df0dc8edcc46c1c246cd74df17de0dc8041db99e87cd5a2d  youtube_search-0.1.7.difypkg
fbbcf51b26b42eda4265e1aa0feae52b5a097254c5aead9e5cac3e37f8139a18  youtube_search_extended-0.1.7.difypkg
ed4e353ed6c62a7f02076866b02641b8377397e74d187a9b57d85171c2b6ab15  youtube_suggestions-0.1.7.difypkg
8080d8ab67096038ea2e9fdf88fe80306e699a0e18fb2d116d00cf0e611b2a68  youtube_trainability-0.1.7.difypkg
b40d73f8d17a758b772a9356827d75bcbf9ca3a39ba37fa49639e63fea0135e1  youtube_transcript-0.1.7.difypkg
4656aa79f4f25384e1ecac101dc692a91a8b5068416fbebf921dee8e00128f46  flashdata-google-search-suite-0.1.7.difybndl
3f999ab63af1bf99a4dd11b63707c0d01f671ed4c7af05b8280798081a27a254  flashdata-youtube-suite-0.1.7.difybndl
44005b6a8628f64b63399ca0a39dd055fd1c91c0a52b34ffc5409a76b2348d49  flashdata-0.2.7.difypkg
```

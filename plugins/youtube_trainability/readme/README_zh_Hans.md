# YouTube 许可元数据（YouTube License Metadata）

查询 YouTube 视频公开元数据中的 Creative Commons 许可标签分类（接口名 `youtube_trainability`）。注意：本工具仅返回公开许可元数据，不代表读取创作者训练设置，也不授予训练或复用许可。

[免费试用（无需绑卡）](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_trainability-task) · [中文 API 文档](https://flashdata.dev/zh/docs/sources/youtube_trainability?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_trainability-task) · [价格方案](https://flashdata.dev/zh/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_trainability-task) · [托管 MCP](https://flashdata.dev/mcp?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_trainability-task)

## 快速配置

1. 前往 [flashdata.dev](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_trainability-task) 注册并开启**免费试用（无需绑卡）**，创建 FlashData API Key。
2. 在 Dify **1.17.1+** 插件市场安装 **flashdata-dev** 发布的 [YouTube 许可元数据](https://marketplace.dify.ai/plugin/flashdata-dev/youtube_trainability)。
3. 在插件凭据设置中填入具备 `youtube_trainability` 权限的 FlashData API Key。验证密钥免费且不消耗额度，无需单独申请 Google 或 YouTube API Key。
4. 导入 [示例工作流](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_trainability/youtube_trainability.yml) 或将该工具加入现有工作流 / Agent，选择已配置的 FlashData 凭据即可运行。

## 使用与输出格式

- **核心输入**：在 Start 节点填入 `video_id`（例如 `dQw4w9WgXcQ`），其余筛选参数可在工具节点中配置。
- **JSON 模式（默认，`response_format=json`）**：`json` 消息数组完整保留 API 结构化字段，主要数据位于 `results[0]` 中的许可分类字段（完整工作流路径：`results[0].results[0]`），100% 兼容既有工作流。
- **Markdown 模式（`response_format=markdown`）**：通过 FlashData 原生 `X-Respond-With: markdown` 返回精简 Markdown，`text` 输出可直接送入大模型节点做总结或 RAG，节省 Token。

## 价格、网络与限制

- **插件开源免费**：基于 MIT 协议免费安装；Dify 托管与大模型费用另计。
- **免绑卡免费试用**：所有开发者和团队注册验证邮箱即可领取共享试用额度，覆盖 Google Search、YouTube Data 与 YouTube Download。
- **透明按量单价**：支持 **$0/月基础费按量计费**（也提供 $49/月起的可选月付套餐），YouTube Data 阶梯单价低至 **$0.20 / 1,000 次请求起**。详情请见 [FlashData 定价页](https://flashdata.dev/zh/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_trainability-task)。
- **网络连接要求**：需允许出站 HTTPS 访问 `https://api.flashdata.dev` 与 `https://data.flashdata.dev`。
- **安全与限额**：提交前本地校验参数，POST 请求绝不自动重试避免重复扣额；错误清晰区分 401/402/403/429；单次 JSON 响应上限 20 MiB。

## 源码与支持

- [源码仓库](https://github.com/rocosen/dify-plugin-flashdata) · [隐私政策](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_trainability/PRIVACY.md) · [发布与验证记录](https://github.com/rocosen/dify-plugin-flashdata/tree/main/docs)
- 如需在 Claude Code、Cursor 或 Windsurf 中使用全部 15 项能力，可直接接入 FlashData 托管远程 MCP（`https://data.flashdata.dev/mcp`）。
- 技术支持：**support@flashdata.dev**（请勿在邮件或工单中附带 API Key 或存储密钥）。

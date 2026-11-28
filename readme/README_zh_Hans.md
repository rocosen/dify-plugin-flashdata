# Google 搜索与 YouTube 工具（FlashData 综合包）

一套插件即可在 Dify 工作流与 Agent 中调用全部 **15 项 Google 搜索与 YouTube 实时能力**（网页/新闻/图片/购物/视频/地点搜索 + YouTube 搜索/扩展搜索/元数据/自动字幕/上传者字幕/许可元数据/频道/联想词/云端视频音频下载）及 2 个异步任务查询工具。

无需维护代理池或脆弱解析器，原生支持结构化 **JSON（默认）** 与 LLM 友好的 **Markdown（`response_format=markdown`）** 双输出。

[免费试用（无需绑卡）](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=plugin-setup) · [价格方案](https://flashdata.dev/zh/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=plugin-pricing) · [托管 MCP](https://flashdata.dev/mcp?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=plugin-setup) · [源码仓库](https://github.com/rocosen/dify-plugin-flashdata)

> 如只需单个功能节点，也可按需安装我们的 [15 个独立能力插件](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/README.md)（带独立 Google / YouTube 图标）。

## 快速配置

1. 前往 [flashdata.dev](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=plugin-setup) 注册并开启**免费试用（无需绑卡）**，创建 FlashData API Key。
2. 在 Dify **1.17.1+** 插件市场安装 **flashdata-dev** 发布的 **Google Search & YouTube Tools**。
3. 在插件凭据中填入 FlashData API Key（验证密钥免费不扣额度，无需单独申请 Google/YouTube Key）；仅使用视频下载时才需配置 **下载存储配置 JSON**。
4. 导入 [示例工作流](https://github.com/rocosen/dify-plugin-flashdata/blob/main/examples/README.md) 或将节点加入工作流 / Agent，按需选择 `response_format` 为 `json` 或 `markdown`。

## 价格、网络与限制

- **插件开源免费**：MIT 协议免费安装；Dify 托管与模型费用另计。
- **免绑卡免费试用**：一套共享试用额度覆盖全部 15 项接口。
- **透明按量单价**：支持 **$0/月基础费按量计费**（可选 $49/月起月付套餐），阶梯单价低至 **Google Search $0.40/千次起**、**YouTube Data $0.20/千次起**、**YouTube Download $0.04/GB（$40/TB）起**。
- **网络连接要求**：需允许出站 HTTPS 访问 `https://api.flashdata.dev` 与 `https://data.flashdata.dev`（视频下载结果读取可信存储域名，不透传 API Key）。

## 源码与支持

- [源码仓库](https://github.com/rocosen/dify-plugin-flashdata) · [隐私政策](https://github.com/rocosen/dify-plugin-flashdata/blob/main/PRIVACY.md) · [安全说明](https://github.com/rocosen/dify-plugin-flashdata/blob/main/SECURITY.md) · [MIT 许可](https://github.com/rocosen/dify-plugin-flashdata/blob/main/LICENSE) · [托管 MCP (`https://data.flashdata.dev/mcp`)](https://flashdata.dev/mcp?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=plugin-setup)
- 支持邮箱：**support@flashdata.dev**（请勿附带 API Key 或存储密钥）。

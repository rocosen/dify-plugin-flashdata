# YouTube 视频下载（YouTube Download）

通过 FlashData 全托管云端下载基础设施异步交付 YouTube 视频、纯音频或时间片段至你自有的 S3、GCS、Azure、R2 等对象存储，免自建服务器与代理。插件内含 **YouTube Download**、**查询任务状态（Get Job）** 与 **获取任务结果（Get Job Results）** 三个工具。

[免费试用（无需绑卡）](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task) · [中文 API 文档](https://flashdata.dev/zh/docs/sources/youtube_download?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task) · [价格方案](https://flashdata.dev/zh/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task) · [托管 MCP](https://flashdata.dev/mcp?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task)

## 快速配置

1. 前往 [flashdata.dev](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task) 注册并开启**免费试用（无需绑卡）**，创建 FlashData API Key。
2. 在 Dify **1.17.1+** 插件市场安装 **flashdata-dev** 发布的 [YouTube 视频下载](https://marketplace.dify.ai/plugin/flashdata-dev/youtube_download)。
3. 在插件凭据设置中填入具备 `youtube_download` 权限的 FlashData API Key（验证免费且不消耗额度，无需单独申请 YouTube API Key），并在 **下载存储配置 JSON（可选）** 中填入自有对象存储配置：

```json
{"storage_type":"s3","storage_url":"your-bucket-name","region":"us-east-1","access_key":"YOUR_STORAGE_ACCESS_KEY","secret_key":"YOUR_STORAGE_SECRET_KEY","object_prefix":"dify-videos"}
```

该存储凭据仅保存在 Dify 凭据中，不会暴露给大模型参数，也不会写入导出的工作流 YAML。
4. 导入 [下载工作流](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_download/youtube_download.yml)、[查询任务工作流](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_download/get_job.yml) 与 [获取结果工作流](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_download/get_job_results.yml)，选择已配置的凭据即可运行。

## 使用与输出格式

- **第一步（提交下载）**：运行 **YouTube Download**，在 Start 节点填入 `video_id`（视频 ID 或链接），保存返回回执中的任务 ID（`receipt[0].id`）。
- **第二步（查询进度）**：运行 **查询任务状态（Get Job）** 轮询进度，**切勿重复运行 YouTube Download 轮询**，以免重复提交下载任务。
- **第三步（获取结果，`response_format`）**：任务完成后运行 **获取任务结果（Get Job Results）**：
  - **JSON 模式（默认，`response_format=json`）**：读取 `results[0].output.results[0]` 中的完整结构化上传清单（含 `file_url`、`file_size`、`md5`、`output_format` 等）。
  - **Markdown 模式（`response_format=markdown`）**：通过 FlashData 原生 `X-Respond-With: markdown` 在 `text` 中直接返回适合大模型阅读的精简 Markdown 结果摘要（`response_format` 仅作用于 **Get Job Results**，下载提交节点不接收此参数）。

## 价格、网络与限制

- **插件开源免费**：基于 MIT 协议免费安装；Dify 托管与大模型费用另计。
- **免绑卡免费试用**：所有开发者和团队注册验证邮箱即可领取共享试用额度，覆盖 Google Search、YouTube Data 与 YouTube Download。
- **透明按量单价**：支持 **$0/月基础费按量计费**（也提供 $49/月起的可选月付套餐），按实际交付流量计费，阶梯单价低至 **$0.04 / GB（$40 / TB）起**。详情请见 [FlashData 定价页](https://flashdata.dev/zh/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task)。
- **网络连接要求**：需允许出站 HTTPS 访问 `https://api.flashdata.dev` 与 `https://data.flashdata.dev`。在 `json` 模式下，**Get Job Results** 会从 API 访问接口返回的可信结果存储域名（不转发 API Key）拉取已完成任务的 JSON 清单；JSON 结果保留 24 小时，媒体文件保留策略取决于你的云存储设置。
- **安全与限额**：提交前本地校验参数，POST 提交绝不自动重试；错误清晰区分 401/402/403/429；单次 JSON 响应上限 20 MiB。

## 源码与支持

- [源码仓库](https://github.com/rocosen/dify-plugin-flashdata) · [隐私政策](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_download/PRIVACY.md) · [发布与验证记录](https://github.com/rocosen/dify-plugin-flashdata/tree/main/docs)
- 如需在 Claude Code、Cursor 或 Windsurf 中使用全部 15 项能力，可直接接入 FlashData 托管远程 MCP（`https://data.flashdata.dev/mcp`）。
- 技术支持：**support@flashdata.dev**（请勿在邮件或工单中附带 API Key 或存储密钥）。

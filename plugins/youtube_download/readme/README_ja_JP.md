# YouTube 動画ダウンロード（YouTube Download）

FlashData のマネージドクラウド基盤で YouTube の動画・音声・指定区間クリップを非同期ダウンロードし、ご自身の S3 / GCS / Azure / R2 等へ直接配信します。プロキシ運用は不要で、**YouTube Download**・**ジョブ状態取得（Get Job）**・**ジョブ結果取得（Get Job Results）** の 3 ツールを同梱しています。

[無料トライアルを開始（クレジットカード不要）](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task) · [日本語 API ドキュメント](https://flashdata.dev/ja/docs/sources/youtube_download?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task) · [料金プラン](https://flashdata.dev/ja/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task) · [ホスト型 MCP](https://flashdata.dev/mcp?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task)

## セットアップ

1. [flashdata.dev](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task) でアカウントを作成し、**無料トライアル（クレジットカード不要）**で FlashData API キーを発行します。
2. Dify **1.17.1+** のマーケットプレイスから **flashdata-dev** の [YouTube 動画ダウンロード](https://marketplace.dify.ai/plugin/flashdata-dev/youtube_download) をインストールします。
3. プロバイダー設定で `youtube_download` にアクセスできる FlashData API キー（キー検証は無料、個別 YouTube キー不要）と **ダウンロード先ストレージ JSON** を入力します：

```json
{"storage_type":"s3","storage_url":"your-bucket-name","region":"us-east-1","access_key":"YOUR_STORAGE_ACCESS_KEY","secret_key":"YOUR_STORAGE_SECRET_KEY","object_prefix":"dify-videos"}
```

ストレージ認証情報は Dify 認証情報として保護され、LLM ツール引数やエクスポートされたワークフロー YAML には含まれません。
4. [ダウンロードワークフロー](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_download/youtube_download.yml)・[Get Job](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_download/get_job.yml)・[Get Job Results](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_download/get_job_results.yml) をインポートし、認証情報を選択して実行します。

## 使い方と出力形式

- **手順 1（ジョブ登録）**：**YouTube Download** の Start ノードに `video_id`（動画 ID または URL）を入力して実行し、返却されたジョブ ID（`receipt[0].id`）を保存します。
- **手順 2（進捗確認）**：**ジョブ状態取得（Get Job）** で完了状態を確認します。進捗確認のために **YouTube Download** を再実行しないでください（新規ジョブが登録されます）。
- **手順 3（結果取得・`response_format`）**：完了後に **ジョブ結果取得（Get Job Results）** を実行します。
  - **JSON モード（デフォルト：`response_format=json`）**：`results[0].output.results[0]` から `file_url`・`file_size`・`md5` 等を含む構造化アップロードマニフェストを取得します。
  - **Markdown モード（`response_format=markdown`）**：FlashData の `X-Respond-With: markdown` を用いて LLM 向けの簡潔な Markdown 要約を `text` に出力します（`response_format` は **Get Job Results** のパラメータであり、ダウンロード登録ノードには指定しません）。

## 料金・接続要件・制限事項

- **プラグイン無料**：MIT ライセンスで無料インストール可能（Dify 運用費・LLM 費用は別途）。
- **無料トライアル**：クレジットカード不要で無料トライアルを開始でき、Google Search・YouTube Data・YouTube Download 全体で共通クレジットを利用できます。
- **料金レート**：**月額基本料 $0 の従量課金**（または $49/月〜の月額プラン）に対応し、実配信データ量に応じて **$0.04 / GB（$40 / TB）〜** 利用できます。最新の詳細は [FlashData 料金ページ](https://flashdata.dev/ja/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=youtube_download-task) をご確認ください。
- **接続要件**：`https://api.flashdata.dev` および `https://data.flashdata.dev` へのアウトバウンド HTTPS 接続が必要です。`json` モードで完了済みジョブ結果を取得する際は、API アクセス応答で返される信頼済み結果ストレージオリジンへ API キーを付与せずにアクセスします（JSON 結果は完了後 24 時間保持）。
- **安全性と上限**：送信前にパラメータをローカル検証し、POST 送信の自動リトライは行いません。401 / 402 / 403 / 429 エラーを明確に区別し、JSON レスポンス上限は 20 MiB です。

## ソースコード・サポート

- [ソースリポジトリ](https://github.com/rocosen/dify-plugin-flashdata) · [プライバシーポリシー](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/youtube_download/PRIVACY.md) · [検証・リリースノート](https://github.com/rocosen/dify-plugin-flashdata/tree/main/docs)
- Claude Code・Cursor・Windsurf 等から全 15 機能を利用する場合は、ホスト型リモート MCP（`https://data.flashdata.dev/mcp`）も利用できます。
- サポート：**support@flashdata.dev**（API キーやストレージ認証情報は記載しないでください）。

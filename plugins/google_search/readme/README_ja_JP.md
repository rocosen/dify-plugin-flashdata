# Google 検索（Google Search）

FlashData のマネージド基盤でリアルタイム Google ウェブ検索を実行し、順位付きリンク・タイトル・スニペット・SERP 特徴を取得できます。プロキシ運用や HTML パーサー保守は不要で、構造化 JSON と LLM 向け Markdown の両方に対応します。

[無料トライアルを開始（クレジットカード不要）](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=google_search-task) · [日本語 API ドキュメント](https://flashdata.dev/ja/docs/sources/google_search?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=google_search-task) · [料金プラン](https://flashdata.dev/ja/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=google_search-task) · [ホスト型 MCP](https://flashdata.dev/mcp?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=google_search-task)

## セットアップ

1. [flashdata.dev](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=google_search-task) でアカウントを作成し、**無料トライアル（クレジットカード不要）**で FlashData API キーを発行します。
2. Dify **1.17.1+** のマーケットプレイスから **flashdata-dev** の [Google 検索](https://marketplace.dify.ai/plugin/flashdata-dev/google_search) をインストールします。
3. プロバイダー設定で `google_search` にアクセスできる FlashData API キーを入力します。キー検証は無料でクレジットを消費せず、Google や YouTube の個別キーは不要です。
4. [サンプルワークフロー](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/google_search/google_search.yml) をインポートするか既存フローにノードを追加し、認証情報を選択して実行します。

## 使い方と出力形式

- **主要入力**：Start ノードに `query`（例：`Dify workflow automation`）を指定し、その他オプションをツールノードで設定します。
- **JSON モード（デフォルト：`response_format=json`）**：構造化フィールドをそのまま返し、主要データは `results[0].organic`（`title`、`link`、`snippet`、`position` を含む）（ワークフロー出力パス：`results[0].results[0].organic`）に格納されます。
- **Markdown モード（`response_format=markdown`）**：FlashData の `X-Respond-With: markdown` を利用し、LLM 要約や RAG にそのまま渡せる簡潔な Markdown を `text` として返します。

## 料金・接続要件・制限事項

- **プラグイン無料**：MIT ライセンスで無料インストール可能（Dify 運用費・LLM 費用は別途）。
- **無料トライアル**：クレジットカード不要で無料トライアルを開始でき、Google Search・YouTube Data・YouTube Download 全体で共通クレジットを利用できます。
- **料金レート**：**月額基本料 $0 の従量課金**（または $49/月〜の月額プラン）に対応し、Google Search はボリュームレートで **1,000 リクエストあたり $0.40〜** 利用できます。最新の詳細は [FlashData 料金ページ](https://flashdata.dev/ja/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=google_search-task) をご確認ください。
- **接続要件**：`https://api.flashdata.dev` および `https://data.flashdata.dev` へのアウトバウンド HTTPS 接続が必要です。
- **安全性と上限**：送信前にパラメータをローカル検証し、POST 送信の自動リトライは行いません。401 / 402 / 403 / 429 エラーを明確に区別し、JSON レスポンス上限は 20 MiB です。

## ソースコード・サポート

- [ソースリポジトリ](https://github.com/rocosen/dify-plugin-flashdata) · [プライバシーポリシー](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/google_search/PRIVACY.md) · [検証・リリースノート](https://github.com/rocosen/dify-plugin-flashdata/tree/main/docs)
- Claude Code・Cursor・Windsurf 等から全 15 機能を利用する場合は、ホスト型リモート MCP（`https://data.flashdata.dev/mcp`）も利用できます。
- サポート：**support@flashdata.dev**（API キーやストレージ認証情報は記載しないでください）。

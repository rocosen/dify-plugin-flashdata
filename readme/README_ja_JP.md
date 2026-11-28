# Google 検索 & YouTube ツール（FlashData 統合パッケージ）

1 つのプラグインで **15 種類の Google 検索・YouTube API ツール**（ウェブ・ニュース・画像・ショッピング・動画・プレイス検索、YouTube 検索・拡張検索・メタデータ・自動字幕・手動字幕・ライセンス情報・チャンネル・サジェスト・クラウドダウンロード）と 2 つの非同期ジョブツールを Dify ワークフロー／エージェントに組み込めます。

プロキシ管理や HTML パーサー保守は不要。構造化 **JSON（デフォルト）** と LLM 向け **Markdown（`response_format=markdown`）** の両方に対応しています。

[無料トライアルを開始（クレジットカード不要）](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=plugin-setup) · [料金プラン](https://flashdata.dev/ja/pricing?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=plugin-pricing) · [ホスト型 MCP](https://flashdata.dev/mcp?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=plugin-setup) · [ソースコード](https://github.com/rocosen/dify-plugin-flashdata)

> 単一機能のみ利用したい場合は、[15 個の独立プラグイン](https://github.com/rocosen/dify-plugin-flashdata/blob/main/plugins/README.md)（Google / YouTube 専用アイコン付き）も選べます。

## セットアップ

1. [flashdata.dev](https://flashdata.dev/signup?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=plugin-setup) で**無料トライアル（クレジットカード不要）**を開始し、FlashData API キーを発行します。
2. Dify **1.17.1+** で **flashdata-dev** の **Google Search & YouTube Tools** をインストールします。
3. プロバイダー設定に API キーを入力します（キー検証は無料、Google / YouTube 個別キー不要）。動画ダウンロード時のみストレージ JSON を設定してください。
4. [サンプルワークフロー](https://github.com/rocosen/dify-plugin-flashdata/blob/main/examples/README.md) をインポートするかエージェントに追加し、`response_format`（`json` または `markdown`）を選択して実行します。

## 料金・接続要件・制限事項

- **プラグイン無料**：MIT ライセンスで無料インストール可能。
- **無料トライアル**：クレジットカード不要で全 15 ソース共通のトライアルクレジットが利用できます。
- **料金レート**：**月額基本料 $0 の従量課金**（または $49/月〜の月額プラン）。ボリュームレートは **Google Search $0.40/1k〜**、**YouTube Data $0.20/1k〜**、**YouTube Download $0.04/GB（$40/TB）〜**。
- **接続要件**：`https://api.flashdata.dev` および `https://data.flashdata.dev` への HTTPS 接続が必要です。

## サポート

- [ソースリポジトリ](https://github.com/rocosen/dify-plugin-flashdata) · [プライバシーポリシー](https://github.com/rocosen/dify-plugin-flashdata/blob/main/PRIVACY.md) · [セキュリティポリシー](https://github.com/rocosen/dify-plugin-flashdata/blob/main/SECURITY.md) · [MIT ライセンス](https://github.com/rocosen/dify-plugin-flashdata/blob/main/LICENSE) · [ホスト型 MCP (`https://data.flashdata.dev/mcp`)](https://flashdata.dev/mcp?utm_source=dify&utm_medium=integration&utm_campaign=intent_gtm_2026q4&utm_content=plugin-setup)
- お問い合わせ：**support@flashdata.dev**（API キーや認証情報は記載しないでください）。

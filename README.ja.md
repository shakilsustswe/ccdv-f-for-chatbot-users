# CCDV-F 学習キット

[English](README.md) | 日本語

Claude Certified Developer – Foundations（CCDV-F）向けのオリジナル練習教材です。
Claude をチャットボットとしてしか使ったことがない人が、API・MCP・Claude Code を実際に手を動かして学べるように作りました。
**本物の試験問題ではありません。** 公開されている公式ドキュメントをもとに作成しています。

## 使い方

`CCDV-F_Hands-on_Trainer.html` をダウンロードしてブラウザで開くだけです（インストール不要）。
画面左上の **EN / 日本語** ボタンで言語を切り替えられます。ただし、本番試験は英語での受験をおすすめします。

トレーナーの内容:

- 8 つのモジュール（Learn・Try it・Quiz・Lab）
- トラブルシューティング演習（シナリオ別、レベル 1〜7）
  - レベル 6「詳細設定」: フックの戻り値、スキル設定、ClaudeAgentOptions、tool_result、MCP スコープ
  - レベル 7「設計判断」: MCP、サブエージェント、プロンプトキャッシュ、プラグイン、チーム設定、エラーコード
- 70 問の模擬試験（120 分タイマー、ペース配分の目安、フラグ機能、ドメイン別スコア）
- 学習状況ダッシュボード（結果はブラウザ内にのみ保存）

## フォルダ構成

| パス | 内容 |
|---|---|
| `CCDV-F_Hands-on_Trainer.html` | トレーナー本体（ビルドで生成されるファイル。直接編集しない） |
| `CCDV-F_One-Page_Checklist.html` | 1 ページのチェックリスト |
| `Module*_Exercise.md`、`Claude_Code_Level2_Exercise.md` | モジュール別の演習 |
| `mcp_lab/` | 小さな MCP サーバーの演習 |
| `src/trainer_base.html` | トレーナーの英語版ソース（編集するのはこちら） |
| `src/questions/*.py` | レベル 6・レベル 7 の問題 |
| `src/levels/*.json` | 問題スクリプトの出力 |
| `src/i18n/en_*.json`、`ja_*.json` | 英語の文字列と日本語訳 |
| `src/i18n_runtime.js` | 日本語切り替えのコード |
| `src/build.py` | トレーナーをビルドするスクリプト |

## トレーナーを変更するには

```powershell
python src/questions/arch_q.py    # 問題を変えたときだけ（src/i18n/en_arch.json も更新される）
python src/build.py               # CCDV-F_Hands-on_Trainer.html を生成
git add -A
git commit -m "変更内容を書く"
```

新しい英語の文字列に日本語訳がない場合、`build.py` が警告を出します。
`src/i18n/ja_*.json` のどれかに訳を追加して、もう一度ビルドしてください。

## 注意

- 試験のルール（NDA）により、本番の試験で見た問題や、その内容を思い出して書いたものは追加しないでください。
- API キーや `.env` ファイルはコミットしないでください（`.gitignore` で除外しています）。
- 公式ドキュメントは更新されます。試験前に最新の内容を確認してください。

## ライセンス

[CC BY 4.0](LICENSE)（クリエイティブ・コモンズ 表示 4.0 国際）。作者（shakilsustswe）のクレジットとライセンスへのリンクを表示すれば、商用を含めて自由に共有・改変できます。

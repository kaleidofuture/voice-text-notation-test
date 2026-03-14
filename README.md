# AI音声生成 テキスト表記検証

日本語テキストをAI音声エンジンに渡すとき、**表記方法（カタカナ・ひらがな・英語そのまま）によって読み上げ精度がどう変わるか**を検証したリポジトリです。

詳しい結果は[検証ジャーナル記事](https://kaleidofuture.com/journal/voice-text-notation/)で解説しています。

## 検証結果（要約）

| モデルタイプ | ベース戦略 | 補助 |
|-------------|-----------|------|
| 多言語モデル（Florian等） | カタカナ置換 | — |
| 日本語ネイティブモデル（Nanami/Keita等） | 英語そのまま | 読み間違い箇所だけスポット置換 |

**モデルの種類によって最適な表記戦略が異なる**ことが分かりました。

## ディレクトリ構成

```
├── test_texts/          # 検証用テストケース定義
│   ├── test_cases.json
│   └── test_cases_readable.txt
├── scripts/             # 音声生成スクリプト
│   ├── generate_edge_tts.py    # edge-tts用（無料）
│   └── generate_openai_tts.py  # OpenAI TTS用（要APIキー）
├── output/              # 生成された音声ファイル（mp3）
│   └── edge_tts/
│       ├── de_DE_FlorianMultilingual/
│       ├── ja_JP_Keita/
│       └── ja_JP_Nanami/
└── results/             # 検証結果
    ├── edge_tts_findings.md
    └── evaluation_template.md
```

## 使い方

### edge-tts（無料）

```bash
pip install edge-tts
python scripts/generate_edge_tts.py
```

### OpenAI TTS（有料）

```bash
pip install openai
export OPENAI_API_KEY=your-key-here
python scripts/generate_openai_tts.py
```

## テストケース

5カテゴリ x 4表記パターン x 3ボイスモデル = **60ファイル**を生成・比較しています。

| カテゴリ | 例 |
|---------|-----|
| 技術用語 | Claude Code、API |
| 固有名詞 | Anthropic、Gemini |
| 難読漢字 | 脆弱性、冪等性 |
| バージョン番号 | v2.1.3 |
| 英単語混在文 | deploy、GitHub Actions |

## ボイスモデル

| ボイス | 特徴 |
|--------|------|
| `ja-JP-NanamiNeural` | 日本語女性（標準） |
| `ja-JP-KeitaNeural` | 日本語男性（標準） |
| `de-DE-FlorianMultilingualNeural` | 多言語男性 |

## ライセンス

MIT

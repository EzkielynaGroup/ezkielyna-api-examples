# コーディングエージェント向け Kimi・GLM・DeepSeek API 料金比較

[English](README.md) · [Indonesia](id.md) · [Melayu](ms.md) · [中文](zh.md) · [日本語](ja.md) · [Español](es.md)

2026年12月15日のEzkielyna料金を100万トークンあたりの米ドルで表示します。1回の入力は10,000トークンで、そのうち5,000がキャッシュにヒットし、出力は2,000トークンです。右端は丸める前の単価で計算した50回分の合計です。

| モデル / グループ | 入力 | キャッシュ入力 | 出力 | 50回の合計 |
|---|---:|---:|---:|---:|
| kimi-k3.1-pro / premium | 1.613652 | 0.161365 | 8.440639 | 1.287818 |
| glm-5.4 / default | 0.504000 | 0.093593 | 1.584022 | 0.307800 |
| deepseek-v4.1-flash-1214 / default | 0.150000 | 0.003000 | 0.600000 | 0.098250 |

APIキーのグループを確認してください。キャッシュのヒット数はリクエストごとに異なります。ここでは費用のみを比較します。

## Python

リポジトリのルートで Python 3.9 以降を使います。最初のコマンドはオフライン用、次は公開カタログ用です。どちらもキー不要です。入力にはキャッシュ分も含めます。

```sh
python3 coding-cost/compare.py
python3 coding-cost/compare.py --live --input 10000 --cached 5000 --output 2000 --requests 50
```

[JSON](https://ezkielyna.com/data/model-catalog-v1.json) · [USD](https://ezkielyna.com/updates/api-catalog-december-15) · [キャッシュ費用](https://ezkielyna.com/updates/deepseek-cache-cost-example)

## Aider + Claude Sonnet 5

Aider をインストールし、プリペイド残高と Claude Sonnet 5 を使える premium グループのキーを用意します。Bash の非表示入力でキーを入力します。openai/ を付けてください。送信時に残高を消費します。

```bash
(
  export OPENAI_API_BASE=https://api.ezkielyna.store/v1
  read -rsp "API key: " OPENAI_API_KEY || exit 1
  echo
  export OPENAI_API_KEY
  aider --model openai/claude-sonnet-5
)
```

[Aider](https://aider.chat/docs/llms/openai-compat.html) · [Ezkielyna API](https://ezkielyna.store/panduan/aider) · [API Credit](https://ezkielyna.store/api-credit)

# Kimi, GLM and DeepSeek API prices for a coding agent

[English](README.md) · [Indonesia](id.md) · [Melayu](ms.md) · [中文](zh.md) · [日本語](ja.md) · [Español](es.md)

Rates are in USD of Ezkielyna credit per million tokens on 15 December 2026. Each of 50 requests uses 10,000 input tokens, including 5,000 cache hits, plus 2,000 output tokens. Only the last column shows the total cost. Calculations use unrounded rates.

| Model / group | Input | Cached input | Output | 50 calls |
|---|---:|---:|---:|---:|
| kimi-k3.1-pro / premium | 1.613652 | 0.161365 | 8.440639 | 1.287818 |
| glm-5.4 / default | 0.504000 | 0.093593 | 1.584022 | 0.307800 |
| deepseek-v4.1-flash-1214 / default | 0.150000 | 0.003000 | 0.600000 | 0.098250 |

Check the key group before comparing costs. Cache hits vary by request. This example measures cost only.

## Python

Run the first command offline with Python 3.9+ from the repository root. The second reads the public catalog. Neither needs a key. Cached tokens are part of input.

```sh
python3 coding-cost/compare.py
python3 coding-cost/compare.py --live --input 10000 --cached 5000 --output 2000 --requests 50
```

[JSON](https://ezkielyna.com/data/model-catalog-v1.json) · [USD](https://ezkielyna.com/updates/api-catalog-december-15) · [Cache calculation](https://ezkielyna.com/updates/deepseek-cache-cost-example)

## Aider + Claude Sonnet 5

Install Aider first. Use prepaid API credit and a key with access to Claude Sonnet 5 in the premium group. In Bash, enter the key at the hidden prompt. Keep the openai/ prefix. Sending prompts costs credit.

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

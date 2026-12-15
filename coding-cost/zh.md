# 编程智能体的 Kimi、GLM 和 DeepSeek API 价格对比

[English](README.md) · [Indonesia](id.md) · [Melayu](ms.md) · [中文](zh.md) · [日本語](ja.md) · [Español](es.md)

单价按 2026 年 12 月 15 日 Ezkielyna 每百万 token 消耗的美元额度计算。共请求 50 次，每次输入 10,000 个 token，其中 5,000 个命中缓存，另有 2,000 个输出 token。最后一列是按未舍入单价计算的总费用。

| 模型 / 分组 | 输入 | 缓存命中 | 输出 | 50 次总费用 |
|---|---:|---:|---:|---:|
| kimi-k3.1-pro / premium | 1.613652 | 0.161365 | 8.440639 | 1.287818 |
| glm-5.4 / default | 0.504000 | 0.093593 | 1.584022 | 0.307800 |
| deepseek-v4.1-flash-1214 / default | 0.150000 | 0.003000 | 0.600000 | 0.098250 |

请核对 API 密钥分组。缓存命中量因请求而异。本例仅比较费用。

## Python

在仓库根目录用 Python 3.9+ 运行。第一条命令离线计算，第二条读取公开目录。均无需密钥。输入总量包含缓存命中的 token。

```sh
python3 coding-cost/compare.py
python3 coding-cost/compare.py --live --input 10000 --cached 5000 --output 2000 --requests 50
```

[JSON](https://ezkielyna.com/data/model-catalog-v1.json) · [USD](https://ezkielyna.com/zh/updates/api-catalog-december-15) · [缓存费用示例](https://ezkielyna.com/zh/updates/deepseek-cache-cost-example)

## Aider + Claude Sonnet 5

先安装 Aider，准备预付额度和可用 Claude Sonnet 5 的 premium 组密钥。在 Bash 隐藏提示中输入密钥。保留 openai/ 前缀。发送请求会消耗额度。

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

# Harga API Kimi, GLM dan DeepSeek untuk ejen pengekodan

[English](README.md) · [Indonesia](id.md) · [Melayu](ms.md) · [中文](zh.md) · [日本語](ja.md) · [Español](es.md)

Kadar dalam USD kredit Ezkielyna bagi sejuta token pada 15 Disember 2026. Setiap satu daripada 50 permintaan menggunakan 10,000 token input termasuk 5,000 daripada cache serta 2,000 token output. Lajur terakhir menunjukkan jumlah kos berdasarkan kadar sebelum pembundaran.

| Model / kumpulan | Input | Input cache | Output | 50 panggilan |
|---|---:|---:|---:|---:|
| kimi-k3.1-pro / premium | 1.613652 | 0.161365 | 8.440639 | 1.287818 |
| glm-5.4 / default | 0.504000 | 0.093593 | 1.584022 | 0.307800 |
| deepseek-v4.1-flash-1214 / default | 0.150000 | 0.003000 | 0.600000 | 0.098250 |

Semak kumpulan kunci API. Penggunaan cache mungkin berbeza bagi setiap permintaan. Contoh ini hanya membandingkan kos.

## Python

Jalankan arahan pertama di luar talian dengan Python 3.9+ dari direktori utama repositori. Arahan kedua membaca katalog awam. Kedua-duanya tanpa kunci. Input termasuk token cache.

```sh
python3 coding-cost/compare.py
python3 coding-cost/compare.py --live --input 10000 --cached 5000 --output 2000 --requests 50
```

[JSON](https://ezkielyna.com/data/model-catalog-v1.json) · [USD](https://ezkielyna.com/ms/updates/api-catalog-december-15) · [Kos cache](https://ezkielyna.com/ms/updates/deepseek-cache-cost-example)

## Aider + Claude Sonnet 5

Pasang Aider dan sediakan kredit prabayar serta kunci kumpulan premium untuk Claude Sonnet 5. Masukkan kunci pada gesaan tersembunyi Bash. Kekalkan awalan openai/. Penghantaran mesej menggunakan kredit.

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

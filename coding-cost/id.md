# Harga API Kimi, GLM dan DeepSeek untuk agen coding

[English](README.md) · [Indonesia](id.md) · [Melayu](ms.md) · [中文](zh.md) · [日本語](ja.md) · [Español](es.md)

Tarif dalam USD kredit Ezkielyna per sejuta token pada 15 Desember 2026. Masing-masing dari 50 permintaan memakai 10.000 token input, termasuk 5.000 dari cache, dan 2.000 token output. Kolom terakhir berisi biaya total berdasarkan tarif sebelum pembulatan.

| Model / grup | Input | Input cache | Output | 50 panggilan |
|---|---:|---:|---:|---:|
| kimi-k3.1-pro / premium | 1.613652 | 0.161365 | 8.440639 | 1.287818 |
| glm-5.4 / default | 0.504000 | 0.093593 | 1.584022 | 0.307800 |
| deepseek-v4.1-flash-1214 / default | 0.150000 | 0.003000 | 0.600000 | 0.098250 |

Cek grup kunci API. Jumlah token yang masuk cache bisa berbeda tiap kali. Contoh ini hanya membandingkan biaya.

## Python

Jalankan perintah pertama secara luring dengan Python 3.9+ dari folder utama repositori. Perintah kedua membaca katalog publik. Keduanya tanpa kunci. Input sudah mencakup token cache.

```sh
python3 coding-cost/compare.py
python3 coding-cost/compare.py --live --input 10000 --cached 5000 --output 2000 --requests 50
```

[JSON](https://ezkielyna.com/data/model-catalog-v1.json) · [USD](https://ezkielyna.com/id/updates/api-catalog-december-15) · [Hitung biaya cache](https://ezkielyna.com/id/updates/deepseek-cache-cost-example)

## Aider + Claude Sonnet 5

Pasang Aider dan siapkan kredit prabayar serta kunci grup premium untuk Claude Sonnet 5. Masukkan kunci di prompt tersembunyi Bash. Pertahankan awalan openai/. Pengiriman pesan memakai kredit.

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

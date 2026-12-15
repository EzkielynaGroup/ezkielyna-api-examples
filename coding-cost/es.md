# Precios de las API de Kimi, GLM y DeepSeek para agentes de programación

[English](README.md) · [Indonesia](id.md) · [Melayu](ms.md) · [中文](zh.md) · [日本語](ja.md) · [Español](es.md)

Tarifas en USD de crédito de Ezkielyna por millón de tokens al 15 de diciembre de 2026. Cada solicitud usa 10.000 tokens de entrada, incluidos 5.000 en caché, y 2.000 de salida. La última columna suma las 50 solicitudes con las tarifas sin redondear.

| Modelo / grupo | Entrada | En caché | Salida | Total de 50 llamadas |
|---|---:|---:|---:|---:|
| kimi-k3.1-pro / premium | 1.613652 | 0.161365 | 8.440639 | 1.287818 |
| glm-5.4 / default | 0.504000 | 0.093593 | 1.584022 | 0.307800 |
| deepseek-v4.1-flash-1214 / default | 0.150000 | 0.003000 | 0.600000 | 0.098250 |

Comprueba el grupo de tu clave. Los aciertos de caché pueden variar. La comparación solo mide el coste.

## Python

Desde la raíz del repositorio, usa Python 3.9 o posterior. El primer comando funciona sin conexión y el segundo consulta el catálogo público. Ninguno requiere clave. La entrada incluye los tokens en caché.

```sh
python3 coding-cost/compare.py
python3 coding-cost/compare.py --live --input 10000 --cached 5000 --output 2000 --requests 50
```

[JSON](https://ezkielyna.com/data/model-catalog-v1.json) · [USD](https://ezkielyna.com/updates/api-catalog-december-15) · [Coste de la caché](https://ezkielyna.com/updates/deepseek-cache-cost-example)

## Aider + Claude Sonnet 5

Instala Aider y prepara saldo prepago y una clave del grupo premium con acceso a Claude Sonnet 5. Introduce la clave cuando Bash la solicite sin mostrarla. Conserva el prefijo openai/. Enviar consultas consume saldo.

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

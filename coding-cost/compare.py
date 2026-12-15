"""Estimate API credit usage. No API key, dependencies or model calls."""
import argparse
import json
from decimal import Decimal
from pathlib import Path
from urllib.request import Request, urlopen

URL = "https://ezkielyna.com/data/model-catalog-v1.json"
OFFERS = (("kimi-k3.1-pro", "premium"), ("glm-5.4", "default"),
          ("deepseek-v4.1-flash-1214", "default"))


def prices(data):
    models = {m["id"]: m for m in data["models"]}
    for model, group in OFFERS:
        rate = models.get(model, {}).get("prices", {}).get(group, {})
        if rate.get("unit") != "usd_balance_per_million_tokens":
            raise ValueError(f"Missing or changed price unit for {model} / {group}")
        values = [rate.get(k) for k in ("input", "cached_input", "output")]
        if any(not isinstance(v, (Decimal, int)) or isinstance(v, bool) or
               not Decimal(v).is_finite() or v < 0 for v in values):
            raise ValueError(f"Invalid or missing price for {model} / {group}")
        yield model, group, tuple(map(Decimal, values))


def estimate(rate, total, cached, output, requests):
    if not 0 <= cached <= total or output < 0 or requests < 1:
        raise ValueError("Require 0 <= cached <= input, output >= 0, requests >= 1")
    a, b, c = rate
    return ((total - cached) * a + cached * b + output * c) * requests / 1000000


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name, default in (("input", 10000), ("cached", 5000), ("output", 2000), ("requests", 50)):
        parser.add_argument("--" + name, type=int, default=default)
    parser.add_argument("--live", action="store_true", help="Read public catalog instead of dated sample")
    args = parser.parse_args()
    try:
        with (urlopen(Request(URL, headers={"User-Agent": "Ezkielyna-Cost-Example/1.0", "Accept": "application/json"}), timeout=15) if args.live else
              Path(__file__).with_name("2026-12-15.json").open("rb")) as f:
            data = json.load(f, parse_float=Decimal)
        print(URL if args.live else "Sample 2026-12-15")
        print("Model / key group | USD per million input / cached / output | total USD")
        for model, group, rate in prices(data):
            cost = estimate(rate, args.input, args.cached, args.output, args.requests)
            print(f"{model} / {group} | {rate[0]} / {rate[1]} / {rate[2]} | {cost:.8f}")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))

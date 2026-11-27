#!/usr/bin/env python3
"""Локальная проверка доступности ссылок из data/*.yml (без внешних зависимостей, кроме PyYAML)."""
import sys, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import yaml

DATA = Path(__file__).resolve().parent.parent / "data"
UA = {"User-Agent": "Mozilla/5.0 (osint-hub link checker)"}


def check(item):
    url = item["url"]
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, headers=UA, method=method)
            with urllib.request.urlopen(req, timeout=15) as r:
                return item["name"], url, r.status
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):  # сайт жив, но блокирует ботов
                return item["name"], url, e.code
            last = e.code
        except Exception as e:  # noqa: BLE001
            last = type(e).__name__
    return item["name"], url, last


def main():
    items = [i for f in sorted(DATA.glob("*.yml")) for i in yaml.safe_load(f.read_text(encoding="utf-8"))["items"]]
    bad = 0
    with ThreadPoolExecutor(8) as ex:
        for name, url, status in ex.map(check, items):
            ok = isinstance(status, int) and status < 400 or status in (403, 429)
            if not ok:
                bad += 1
                print(f"✗ {name}: {url} → {status}")
    print(f"Проверено {len(items)}, проблем: {bad}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

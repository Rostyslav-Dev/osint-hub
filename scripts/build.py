#!/usr/bin/env python3
"""Генерирует docs/resources/*.md и таблицу разделов в README.md из data/*.yml."""
from __future__ import annotations
import sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "docs" / "resources"
README = ROOT / "README.md"
START, END = "<!-- RESOURCES:START -->", "<!-- RESOURCES:END -->"
FREE = {True: "🟢 бесплатно", "freemium": "🟡 частично", False: "🔴 платно"}
REQUIRED = {"name", "url", "desc"}


def load():
    cats = []
    for f in sorted(DATA.glob("*.yml")):
        doc = yaml.safe_load(f.read_text(encoding="utf-8"))
        for it in doc.get("items", []):
            missing = REQUIRED - it.keys()
            if missing:
                sys.exit(f"{f.name}: у «{it.get('name','?')}» нет полей {missing}")
        doc["slug"] = f.stem.split("-", 1)[1]
        cats.append(doc)
    return cats


def render_category(cat) -> str:
    lines = [f"# {cat['title']}", "", cat.get("description", ""), "",
             "| Ресурс | Описание | Доступ | Теги |", "|---|---|---|---|"]
    for it in sorted(cat["items"], key=lambda x: x["name"].lower()):
        tags = ", ".join(f"`{t}`" for t in it.get("tags", []))
        lines.append(f"| [{it['name']}]({it['url']}) | {it['desc']} | {FREE.get(it.get('free', True))} | {tags} |")
    lines += ["", "[← К списку разделов](../../README.md)", ""]
    return "\n".join(lines)


def main() -> None:
    cats = load()
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.md"):
        old.unlink()
    toc = ["| Раздел | Ресурсов |", "|---|---|"]
    total = 0
    for cat in cats:
        (OUT / f"{cat['slug']}.md").write_text(render_category(cat), encoding="utf-8")
        n = len(cat["items"]); total += n
        toc.append(f"| [{cat['title']}](docs/resources/{cat['slug']}.md) | {n} |")
    toc.append(f"| **Всего** | **{total}** |")
    block = f"{START}\n" + "\n".join(toc) + f"\n{END}"
    text = README.read_text(encoding="utf-8")
    if START not in text:
        sys.exit("В README.md нет маркеров RESOURCES")
    pre, rest = text.split(START, 1)
    _, post = rest.split(END, 1)
    README.write_text(pre + block + post, encoding="utf-8")
    print(f"Готово: {len(cats)} разделов, {total} ресурсов")


if __name__ == "__main__":
    main()

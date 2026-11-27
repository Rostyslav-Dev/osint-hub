# 🔎 OSINT Hub

Курируемая коллекция открытых источников, инструментов и практических гайдов по OSINT (Open Source Intelligence) на русском языке.

![License](https://img.shields.io/badge/license-CC0--1.0-blue) ![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)

> **Принцип:** только открытые данные, только законные цели. Читайте [ETHICS.md](ETHICS.md) перед использованием.

## Быстрый старт

1. Прочитайте [Введение в OSINT](guides/01-getting-started.md)
2. Настройте безопасное рабочее окружение: [OPSEC для исследователя](guides/02-opsec.md)
3. Возьмите [шаблон расследования](checklists/investigation-template.md)
4. Подберите ресурсы в разделах ниже

## Разделы ресурсов

<!-- RESOURCES:START -->
| Раздел | Ресурсов |
|---|---|
| [Общие каталоги и агрегаторы](docs/resources/general.md) | 5 |
| [Поисковые системы и поиск по сети](docs/resources/search-engines.md) | 7 |
| [Домены, DNS и интернет-инфраструктура](docs/resources/domains-infrastructure.md) | 11 |
| [Люди, никнеймы и аккаунты](docs/resources/people-usernames.md) | 6 |
| [Изображения, видео и верификация](docs/resources/images-verification.md) | 7 |
| [Геолокация, карты и спутники](docs/resources/geolocation-maps.md) | 7 |
| [Транспорт: авиа и море](docs/resources/transport.md) | 4 |
| [Компании, санкции и расследования](docs/resources/companies-sanctions.md) | 5 |
| [Россия и СНГ](docs/resources/russia-cis.md) | 6 |
| [Инструменты для установки и автоматизации](docs/resources/tools.md) | 7 |
| [Обучение, практика и CTF](docs/resources/learning.md) | 6 |
| **Всего** | **71** |
<!-- RESOURCES:END -->

Легенда: 🟢 бесплатно · 🟡 есть бесплатный уровень · 🔴 платно

## Гайды

| Гайд | О чём |
|---|---|
| [01. Введение](guides/01-getting-started.md) | Цикл разведки, постановка задачи, источники |
| [02. OPSEC](guides/02-opsec.md) | Изоляция, личные данные, «сокс-пуппеты» |
| [03. Операторы поиска](guides/03-search-operators.md) | Google/Yandex-операторы с примерами |
| [04. Никнеймы и аккаунты](guides/04-usernames.md) | Корреляция профилей без самообмана |
| [05. Верификация изображений](guides/05-image-verification.md) | Обратный поиск, метаданные, признаки подделки |
| [06. Геолокация](guides/06-geolocation.md) | Рабочий процесс определения места съёмки |
| [07. Домены и инфраструктура](guides/07-domains.md) | Пассивная разведка по домену |
| [08. Фиксация доказательств](guides/08-evidence.md) | Архивирование, хеши, цепочка хранения |
| [09. Право и этика](guides/09-legal-ethics.md) | Границы допустимого |

## Чек-листы
- [Шаблон расследования](checklists/investigation-template.md)
- [Шаблон отчёта](checklists/report-template.md)

## Как добавить ресурс

Все ресурсы хранятся в [`data/*.yml`](data/). Добавьте запись, затем:

```bash
pip install -r requirements.txt
python scripts/build.py          # пересобрать таблицы и README
python scripts/check_links.py    # (опционально) проверить ссылки
```

Подробности в [CONTRIBUTING.md](CONTRIBUTING.md).

## Лицензия
[CC0 1.0](LICENSE): используйте свободно.

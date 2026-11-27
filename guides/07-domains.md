# 07. Домены и инфраструктура

Только **пассивные** методы: не сканируйте чужие системы без разрешения.

## Шаги
1. **WHOIS/RDAP:** [ICANN Lookup](https://lookup.icann.org). Многие данные скрыты приватностью.
2. **DNS:** A, AAAA, MX, NS, TXT. Через [ViewDNS](https://viewdns.info), [DNSDumpster](https://dnsdumpster.com).
3. **Поддомены:** [crt.sh](https://crt.sh) (Certificate Transparency).
4. **История:** [SecurityTrails](https://securitytrails.com), [Wayback](https://web.archive.org).
5. **Сервисы:** [Shodan](https://www.shodan.io), [Censys](https://search.censys.io).
6. **Технологии:** [BuiltWith](https://builtwith.com).
7. **Связи:** общий IP, NS, Google Analytics ID, email регистранта.

## Пример: crt.sh
`https://crt.sh/?q=%25.example.com`

## Как интерпретировать
- Общий IP на shared-хостинге ничего не доказывает
- Cloudflare и CDN скрывают реальный хостинг
- Совпадение аналитического ID — сильный признак общего владельца

## Записать в отчёт
Дата запроса, источник, запрос, скриншот/архив результата.

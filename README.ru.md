# Social Hunter — облачный парсер 10 соцсетей и REST API (142 модулей)

> **Pay-as-you-go парсинг соцсетей без ежемесячной подписки:** **TikTok, Instagram, Douyin (Китай), Xiaohongshu (RedNote), YouTube, X/Twitter, Reddit, LinkedIn, Threads и Telegram** с выгрузкой в **Excel (XLSX), CSV, JSON и прямые ссылки MP4 без вотермарки**.

🇬🇧 **English documentation:** [README.md](README.md)

---

## Основные возможности

- **Строгий Pay-as-you-go ($0/мес):** от **$0.005 за запрос**, минимальное пополнение от **$3 (USDT)**, баланс не сгорает, автоматический возврат при ошибках источника.
- **Без прокси, кук и акторов:** вся инфраструктура работает в облаке.
- **10 соцсетей, 142 готовых инструментов:** включая **21 модуль Douyin** и **6 модулей Xiaohongshu** с рабочими ссылками (`xsec_token`).
- **Готовый REST API v1** для Python, Node.js, n8n, Make и AI-агентов (`/api/v1/extract/{network}/{feature}`).
- **Бесплатная проверка схемы и примеров:** на каждой странице модуля можно бесплатно скачать реальный XLSX/CSV/JSON или вызвать `GET https://socialhunterlab.com/api/v1/schema/{network}/{feature}` без API-ключа.

---

## Все 10 платформ (142 модулей)

| Соцсеть | Модулей | Цена от | Ссылки |
|---|---:|---|---|
| **[TikTok](docs/platforms/tiktok.md)** | 31 | $0.005 | [Инструменты](https://socialhunterlab.com/ru/tiktok) · [API-документация](docs/platforms/tiktok.md) |
| **[Douyin (Китай)](docs/platforms/douyin.md)** | 21 | $0.005 | [Инструменты](https://socialhunterlab.com/ru/douyin) · [API-документация](docs/platforms/douyin.md) |
| **[Instagram](docs/platforms/instagram.md)** | 21 | $0.005 | [Инструменты](https://socialhunterlab.com/ru/instagram) · [API-документация](docs/platforms/instagram.md) |
| **[YouTube](docs/platforms/youtube.md)** | 15 | $0.005 | [Инструменты](https://socialhunterlab.com/ru/youtube) · [API-документация](docs/platforms/youtube.md) |
| **[Telegram](docs/platforms/telegram.md)** | 7 | $0.005 | [Инструменты](https://socialhunterlab.com/ru/telegram) · [API-документация](docs/platforms/telegram.md) |
| **[Xiaohongshu (RedNote)](docs/platforms/xiaohongshu.md)** | 6 | $0.005 | [Инструменты](https://socialhunterlab.com/ru/xiaohongshu) · [API-документация](docs/platforms/xiaohongshu.md) |
| **[LinkedIn](docs/platforms/linkedin.md)** | 8 | $0.01 | [Инструменты](https://socialhunterlab.com/ru/linkedin) · [API-документация](docs/platforms/linkedin.md) |
| **[Reddit](docs/platforms/reddit.md)** | 13 | $0.005 | [Инструменты](https://socialhunterlab.com/ru/reddit) · [API-документация](docs/platforms/reddit.md) |
| **[X (Twitter)](docs/platforms/twitter.md)** | 13 | $0.005 | [Инструменты](https://socialhunterlab.com/ru/twitter) · [API-документация](docs/platforms/twitter.md) |
| **[Threads](docs/platforms/threads.md)** | 7 | $0.005 | [Инструменты](https://socialhunterlab.com/ru/threads) · [API-документация](docs/platforms/threads.md) |

---

## Быстрый старт (Python / cURL / n8n)

```bash
# Бесплатная проверка структуры ответа без API-ключа
curl "https://socialhunterlab.com/api/v1/schema/tiktok/user_posts"

# Парсинг через REST API
curl -X POST "https://socialhunterlab.com/api/v1/extract/instagram/hashtag_posts" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "маркетинг", "format": "json"}'
```

- Python-клиент: [examples/python/social_hunter_client.py](examples/python/social_hunter_client.py)
- Примеры для TikTok, Instagram, Douyin, Xiaohongshu, YouTube, Reddit, Telegram: [examples/python/quickstart_examples.py](examples/python/quickstart_examples.py)
- Node.js (Node 18+): [examples/node/extract.mjs](examples/node/extract.mjs)
- Шаблон для n8n: [examples/n8n/social-hunter-workflow.json](examples/n8n/social-hunter-workflow.json)

## Сравнения и тарифы

- [Тарифы Pay-as-you-go (от $0.005)](https://socialhunterlab.com/ru/pricing)
- [Альтернатива Apify без подписки и Compute Units](https://socialhunterlab.com/ru/compare/apify-alternative)
- [Альтернатива Bright Data для соцсетей](https://socialhunterlab.com/ru/compare/bright-data-alternative)
- [Альтернатива SociaVault (Excel, MP4, Китай)](https://socialhunterlab.com/ru/compare/sociavault-alternative)
- [REST API и ключи](https://socialhunterlab.com/ru/api-keys) · [Контакты](https://socialhunterlab.com/ru/contacts)

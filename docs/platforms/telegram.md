# Telegram Scraper & REST API (7 Endpoints)

> Extract structured **Telegram** data into **JSON, CSV, Excel (XLSX), and direct MP4** using [Social Hunter](https://socialhunterlab.com/en/telegram) — Pay-As-You-Go from **$0.005/request**, no monthly subscription, built-in proxies.

- **Web Hub (EN):** https://socialhunterlab.com/en/telegram
- **Веб-хаб (RU):** https://socialhunterlab.com/ru/telegram
- **Public Pricing:** https://socialhunterlab.com/en/pricing
- **API Keys & Live Docs:** https://socialhunterlab.com/en/api-keys

## All 7 Telegram Endpoints

| # | Tool / Module | Endpoint (`POST`) | Price | Free Schema | Web UI |
|---|---|---|---|---|---|
| 1 | **Telegram Channel Info & Stats** | `/api/v1/extract/telegram/channel_info` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/telegram/channel_info) | [EN](https://socialhunterlab.com/en/telegram/channel_info) · [RU](https://socialhunterlab.com/ru/telegram/channel_info) |
| 2 | **Telegram Channel Posts** | `/api/v1/extract/telegram/channel_posts` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/telegram/channel_posts) | [EN](https://socialhunterlab.com/en/telegram/channel_posts) · [RU](https://socialhunterlab.com/ru/telegram/channel_posts) |
| 3 | **Batch Telegram Channel Checker (up to 20)** | `/api/v1/extract/telegram/batch_channel_info` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/telegram/batch_channel_info) | [EN](https://socialhunterlab.com/en/telegram/batch_channel_info) · [RU](https://socialhunterlab.com/ru/telegram/batch_channel_info) |
| 4 | **Similar Telegram Channels** | `/api/v1/extract/telegram/similar_channels` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/telegram/similar_channels) | [EN](https://socialhunterlab.com/en/telegram/similar_channels) · [RU](https://socialhunterlab.com/ru/telegram/similar_channels) |
| 5 | **Telegram In-Channel Keyword Search** | `/api/v1/extract/telegram/channel_search` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/telegram/channel_search) | [EN](https://socialhunterlab.com/en/telegram/channel_search) · [RU](https://socialhunterlab.com/ru/telegram/channel_search) |
| 6 | **Telegram Single Post Analytics** | `/api/v1/extract/telegram/post_detail` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/telegram/post_detail) | [EN](https://socialhunterlab.com/en/telegram/post_detail) · [RU](https://socialhunterlab.com/ru/telegram/post_detail) |
| 7 | **Telegram Post Comments & Discussions** | `/api/v1/extract/telegram/post_comments` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/telegram/post_comments) | [EN](https://socialhunterlab.com/en/telegram/post_comments) · [RU](https://socialhunterlab.com/ru/telegram/post_comments) |

---

## Endpoint Details & cURL Examples

### 1. Telegram Channel Info & Stats
*RU:* Профиль и статистика Telegram-канала

Fetch structured metadata for any public Telegram channel by @username — subscribers, title, verified status, bio description, and URL exported to Excel, CSV, or JSON from $0.005.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/telegram/channel_info`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/telegram/channel_info`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/telegram/channel_info) | [Открыть RU](https://socialhunterlab.com/ru/telegram/channel_info)
- **Parameters:**
  - `channel` (required) — Telegram Channels (@channel or t.me/... URLs, one per line, up to 1,000)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/telegram/channel_info" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel":"durov","format":"json"}'
```

### 2. Telegram Channel Posts
*RU:* Посты Telegram-канала

Scrape complete post histories from any public Telegram channel into Excel (XLSX), CSV, and JSON — including timestamps, full text, view counts, and permalinks with zero Telethon setup or account ban risk.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/telegram/channel_posts`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/telegram/channel_posts`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/telegram/channel_posts) | [Открыть RU](https://socialhunterlab.com/ru/telegram/channel_posts)
- **Parameters:**
  - `channel` (required) — Telegram Channel (@username or t.me link)
  - `limit` (optional) — Posts per Page
  - `pages` (optional) — Pages to fetch (~50 posts/page)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/telegram/channel_posts" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel":"durov","limit":"50","format":"json"}'
```

### 3. Batch Telegram Channel Checker (up to 20)
*RU:* Пакетная проверка Telegram-каналов (до 20 шт)

Audit up to 20 public Telegram channels in a single cloud request — export subscriber counts, titles, verification badges, bio descriptions, and links straight into Excel without Telethon or burner accounts.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/telegram/batch_channel_info`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/telegram/batch_channel_info`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/telegram/batch_channel_info) | [Открыть RU](https://socialhunterlab.com/ru/telegram/batch_channel_info)
- **Parameters:**
  - `channels` (required) — Telegram Channels List (comma or newline separated, up to 20)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/telegram/batch_channel_info" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channels":"durov, telegram, telegramtips","format":"json"}'
```

### 4. Similar Telegram Channels
*RU:* Похожие каналы Telegram

Discover public Telegram channels with overlapping subscriber audiences from any seed @username — export usernames, titles, subscriber counts, and URLs straight into Excel, CSV, or JSON.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/telegram/similar_channels`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/telegram/similar_channels`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/telegram/similar_channels) | [Открыть RU](https://socialhunterlab.com/ru/telegram/similar_channels)
- **Parameters:**
  - `channel` (required) — Seed Telegram Channel (@username or link)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/telegram/similar_channels" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel":"durov","format":"json"}'
```

### 5. Telegram In-Channel Keyword Search
*RU:* Поиск по ключевому слову внутри Telegram-канала

Find every mention of a brand, competitor, ticker, or topic inside any public Telegram channel and export matching posts with dates, view counts, and links straight to Excel or JSON.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/telegram/channel_search`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/telegram/channel_search`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/telegram/channel_search) | [Открыть RU](https://socialhunterlab.com/ru/telegram/channel_search)
- **Parameters:**
  - `channel` (required) — Telegram Channel (@username or t.me link)
  - `query` (required) — Keyword / Brand / Promo Code
  - `limit` (optional) — Max Results (1–100)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/telegram/channel_search" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel":"durov","query":"TON","format":"json"}'
```

### 6. Telegram Single Post Analytics
*RU:* Детальный разбор поста Telegram

Track exact view counts, reactions, publication time, and full copy for any individual public Telegram post by channel and post_id — ideal for 24h/48h ad placement verification from $0.005.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/telegram/post_detail`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/telegram/post_detail`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/telegram/post_detail) | [Открыть RU](https://socialhunterlab.com/ru/telegram/post_detail)
- **Parameters:**
  - `channel` (required) — Telegram post links t.me/channel/123 (one per line, up to 1,000) or @channel
  - `post_id` (optional) — Post ID (auto-extracted if full URL is pasted)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/telegram/post_detail" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel":"durov","post_id":"342","format":"json"}'
```

### 7. Telegram Post Comments & Discussions
*RU:* Комментарии и обсуждения поста Telegram

Extract discussion threads under any public Telegram post (with comments enabled) into Excel, CSV, and JSON — capturing authors, dates, full comment text, reaction counts, and comment permalinks.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/telegram/post_comments`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/telegram/post_comments`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/telegram/post_comments) | [Открыть RU](https://socialhunterlab.com/ru/telegram/post_comments)
- **Parameters:**
  - `channel` (required) — Channel with Comments Enabled (or t.me/channel/123 URL)
  - `post_id` (optional) — Post ID (auto-extracted from full URL)
  - `limit` (optional) — Max Comments (1–100)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/telegram/post_comments" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel":"tginfoen","post_id":"2212","format":"json"}'
```

---

[← Back to all 10 platforms (142 endpoints)](../../README.md)

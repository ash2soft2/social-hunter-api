# Xiaohongshu (RedNote) Scraper & REST API (6 Endpoints)

> Extract structured **Xiaohongshu (RedNote)** data into **JSON, CSV, Excel (XLSX), and direct MP4** using [Social Hunter](https://socialhunterlab.com/en/xiaohongshu) — Pay-As-You-Go from **$0.005/request**, no monthly subscription, built-in proxies.

- **Web Hub (EN):** https://socialhunterlab.com/en/xiaohongshu
- **Веб-хаб (RU):** https://socialhunterlab.com/ru/xiaohongshu
- **Public Pricing:** https://socialhunterlab.com/en/pricing
- **API Keys & Live Docs:** https://socialhunterlab.com/en/api-keys

## All 6 Xiaohongshu (RedNote) Endpoints

| # | Tool / Module | Endpoint (`POST`) | Price | Free Schema | Web UI |
|---|---|---|---|---|---|
| 1 | **RedNote Visual & Image Search** | `/api/v1/extract/xiaohongshu/search_images` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/xiaohongshu/search_images) | [EN](https://socialhunterlab.com/en/xiaohongshu/search_images) · [RU](https://socialhunterlab.com/ru/xiaohongshu/search_images) |
| 2 | **RedNote Creators & Accounts Search** | `/api/v1/extract/xiaohongshu/search_users` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/xiaohongshu/search_users) | [EN](https://socialhunterlab.com/en/xiaohongshu/search_users) · [RU](https://socialhunterlab.com/ru/xiaohongshu/search_users) |
| 3 | **RedNote Creator Posts & Videos Feed** | `/api/v1/extract/xiaohongshu/user_notes` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/xiaohongshu/user_notes) | [EN](https://socialhunterlab.com/en/xiaohongshu/user_notes) · [RU](https://socialhunterlab.com/ru/xiaohongshu/user_notes) |
| 4 | **RedNote Note Comments Scraper** | `/api/v1/extract/xiaohongshu/note_comments` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/xiaohongshu/note_comments) | [EN](https://socialhunterlab.com/en/xiaohongshu/note_comments) · [RU](https://socialhunterlab.com/ru/xiaohongshu/note_comments) |
| 5 | **RedNote Marketplace Products Search** | `/api/v1/extract/xiaohongshu/search_products` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/xiaohongshu/search_products) | [EN](https://socialhunterlab.com/en/xiaohongshu/search_products) · [RU](https://socialhunterlab.com/ru/xiaohongshu/search_products) |
| 6 | **RedNote Product SKU Details (Batch)** | `/api/v1/extract/xiaohongshu/product_detail` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/xiaohongshu/product_detail) | [EN](https://socialhunterlab.com/en/xiaohongshu/product_detail) · [RU](https://socialhunterlab.com/ru/xiaohongshu/product_detail) |

---

## Endpoint Details & cURL Examples

### 1. RedNote Visual & Image Search
*RU:* Поиск картинок и визуалов RedNote

Search and export high-resolution visual references from Xiaohongshu (RedNote) by keyword into Excel, CSV, and JSON — complete with resolution, likes, author credits, and direct note URLs.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/xiaohongshu/search_images`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/xiaohongshu/search_images`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/xiaohongshu/search_images) | [Открыть RU](https://socialhunterlab.com/ru/xiaohongshu/search_images)
- **Parameters:**
  - `keyword` (required) — Image Search Keyword (CN / EN)
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/xiaohongshu/search_images" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword":"壁纸","pages":"1","format":"json"}'
```

### 2. RedNote Creators & Accounts Search
*RU:* Поиск блогеров и аккаунтов RedNote

Discover Xiaohongshu (RedNote) influencers, KOC creators, and brand accounts by keyword — export user_id, Red ID, verified status, bio, and profile URLs directly into Excel or JSON.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/xiaohongshu/search_users`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/xiaohongshu/search_users`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/xiaohongshu/search_users) | [Открыть RU](https://socialhunterlab.com/ru/xiaohongshu/search_users)
- **Parameters:**
  - `keyword` (required) — Search Keyword or Niche (CN / EN)
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/xiaohongshu/search_users" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword":"美食博主","pages":"1","format":"json"}'
```

### 3. RedNote Creator Posts & Videos Feed
*RU:* Все заметки и видео блогера RedNote

Scrape every post and video from any Xiaohongshu (RedNote) creator by user_id into Excel, CSV, and JSON — complete with working xsec_token URLs, saves (collects), likes, comments, shares, and MP4 links.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/xiaohongshu/user_notes`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/xiaohongshu/user_notes`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/xiaohongshu/user_notes) | [Открыть RU](https://socialhunterlab.com/ru/xiaohongshu/user_notes)
- **Parameters:**
  - `user_id` (required) — RedNote Profile URL or User ID
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/xiaohongshu/user_notes" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id":"61b46d790000000010008153","pages":"1","format":"json"}'
```

### 4. RedNote Note Comments Scraper
*RU:* Комментарии под заметками RedNote

Extract comment threads from any Xiaohongshu (RedNote) note into Excel (XLSX), UTF-8 CSV, and JSON — including author profiles, likes, reply counts, and IP region tags with zero Chinese phone verification.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/xiaohongshu/note_comments`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/xiaohongshu/note_comments`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/xiaohongshu/note_comments) | [Открыть RU](https://socialhunterlab.com/ru/xiaohongshu/note_comments)
- **Parameters:**
  - `note_id` (required) — RedNote Note URL or Note ID
  - `sort_strategy` (optional) — Comment Sort
  - `pageArea` (optional) — Comment Area (pageArea)
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/xiaohongshu/note_comments" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"note_id":"697c0eee000000000a03c308","sort_strategy":"latest_v2","format":"json"}'
```

### 5. RedNote Marketplace Products Search
*RU:* Поиск товаров маркетплейса RedNote

Extract product listings from Xiaohongshu (RedNote) Shop by keyword into Excel, CSV, and JSON — complete with CNY & USD pricing, vendor names, shop types, SKU IDs, and images.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/xiaohongshu/search_products`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/xiaohongshu/search_products`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/xiaohongshu/search_products) | [Открыть RU](https://socialhunterlab.com/ru/xiaohongshu/search_products)
- **Parameters:**
  - `keyword` (required) — Product Keyword or Category (CN / EN)
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/xiaohongshu/search_products" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword":"手机壳","pages":"1","format":"json"}'
```

### 6. RedNote Product SKU Details (Batch)
*RU:* Карточка товара RedNote по SKU (пакетно)

Pull live deal prices, original list prices, seller metadata, and product imagery for any Xiaohongshu (RedNote) SKU ID into Excel, CSV, or REST API from $0.005.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/xiaohongshu/product_detail`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/xiaohongshu/product_detail`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/xiaohongshu/product_detail) | [Открыть RU](https://socialhunterlab.com/ru/xiaohongshu/product_detail)
- **Parameters:**
  - `sku_id` (required) — RedNote Product SKU IDs (up to 1,000, one per line)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/xiaohongshu/product_detail" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"sku_id":"669ddd44e05f3700011067ed","format":"json"}'
```

---

[← Back to all 10 platforms (142 endpoints)](../../README.md)

# YouTube Scraper & REST API (15 Endpoints)

> Extract structured **YouTube** data into **JSON, CSV, Excel (XLSX), and direct MP4** using [Social Hunter](https://socialhunterlab.com/en/youtube) — Pay-As-You-Go from **$0.005/request**, no monthly subscription, built-in proxies.

- **Web Hub (EN):** https://socialhunterlab.com/en/youtube
- **Веб-хаб (RU):** https://socialhunterlab.com/ru/youtube
- **Public Pricing:** https://socialhunterlab.com/en/pricing
- **API Keys & Live Docs:** https://socialhunterlab.com/en/api-keys

## All 15 YouTube Endpoints

| # | Tool / Module | Endpoint (`POST`) | Price | Free Schema | Web UI |
|---|---|---|---|---|---|
| 1 | **YouTube Video & Trend Search** | `/api/v1/extract/youtube/video_search` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/youtube/video_search) | [EN](https://socialhunterlab.com/en/youtube/video_search) · [RU](https://socialhunterlab.com/ru/youtube/video_search) |
| 2 | **YouTube Related & Recommended Videos** | `/api/v1/extract/youtube/related_videos` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/youtube/related_videos) | [EN](https://socialhunterlab.com/en/youtube/related_videos) · [RU](https://socialhunterlab.com/ru/youtube/related_videos) |
| 3 | **YouTube Search Autocomplete & SEO Keywords** | `/api/v1/extract/youtube/search_suggestions` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/youtube/search_suggestions) | [EN](https://socialhunterlab.com/en/youtube/search_suggestions) · [RU](https://socialhunterlab.com/ru/youtube/search_suggestions) |
| 4 | **YouTube Shorts Search** | `/api/v1/extract/youtube/shorts_search` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/youtube/shorts_search) | [EN](https://socialhunterlab.com/en/youtube/shorts_search) · [RU](https://socialhunterlab.com/ru/youtube/shorts_search) |
| 5 | **YouTube Channel Search** | `/api/v1/extract/youtube/search_channels` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/youtube/search_channels) | [EN](https://socialhunterlab.com/en/youtube/search_channels) · [RU](https://socialhunterlab.com/ru/youtube/search_channels) |
| 6 | **YouTube Channel Profile & Analytics** | `/api/v1/extract/youtube/channel_info` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/youtube/channel_info) | [EN](https://socialhunterlab.com/en/youtube/channel_info) · [RU](https://socialhunterlab.com/ru/youtube/channel_info) |
| 7 | **YouTube Channel Videos Exporter (up to 1,500+)** | `/api/v1/extract/youtube/channel_videos` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/youtube/channel_videos) | [EN](https://socialhunterlab.com/en/youtube/channel_videos) · [RU](https://socialhunterlab.com/ru/youtube/channel_videos) |
| 8 | **YouTube Channel Shorts Exporter (up to 1,500+)** | `/api/v1/extract/youtube/channel_shorts` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/youtube/channel_shorts) | [EN](https://socialhunterlab.com/en/youtube/channel_shorts) · [RU](https://socialhunterlab.com/ru/youtube/channel_shorts) |
| 9 | **YouTube Channel Community Posts Scraper** | `/api/v1/extract/youtube/channel_posts` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/youtube/channel_posts) | [EN](https://socialhunterlab.com/en/youtube/channel_posts) · [RU](https://socialhunterlab.com/ru/youtube/channel_posts) |
| 10 | **YouTube Video Detail, Stats & SEO Tags** | `/api/v1/extract/youtube/video_detail` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/youtube/video_detail) | [EN](https://socialhunterlab.com/en/youtube/video_detail) · [RU](https://socialhunterlab.com/ru/youtube/video_detail) |
| 11 | **YouTube Video Comments Scraper (up to 1,000+)** | `/api/v1/extract/youtube/video_comments` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/youtube/video_comments) | [EN](https://socialhunterlab.com/en/youtube/video_comments) · [RU](https://socialhunterlab.com/ru/youtube/video_comments) |
| 12 | **YouTube & Shorts MP4 Video Downloader (Batch)** | `/api/v1/extract/youtube/video_download` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/youtube/video_download) | [EN](https://socialhunterlab.com/en/youtube/video_download) · [RU](https://socialhunterlab.com/ru/youtube/video_download) |
| 13 | **YouTube Video & Audio Streams Extractor** | `/api/v1/extract/youtube/video_streams` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/youtube/video_streams) | [EN](https://socialhunterlab.com/en/youtube/video_streams) · [RU](https://socialhunterlab.com/ru/youtube/video_streams) |
| 14 | **YouTube @Handle to Channel ID Resolver (Dev)** | `/api/v1/extract/youtube/dev_channel_id` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/youtube/dev_channel_id) | [EN](https://socialhunterlab.com/en/youtube/dev_channel_id) · [RU](https://socialhunterlab.com/ru/youtube/dev_channel_id) |
| 15 | **YouTube Channel ID to @Handle URL Resolver (Dev)** | `/api/v1/extract/youtube/dev_channel_url` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/youtube/dev_channel_url) | [EN](https://socialhunterlab.com/en/youtube/dev_channel_url) · [RU](https://socialhunterlab.com/ru/youtube/dev_channel_url) |

---

## Endpoint Details & cURL Examples

### 1. YouTube Video & Trend Search
*RU:* Поиск видео и трендов YouTube

Extract YouTube search results by keyword across 30+ countries into Excel (XLSX), CSV, and JSON — with full upload-date, duration, sort, and feature filters starting at $0.005/page and zero Google API quotas.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/youtube/video_search`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/youtube/video_search`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/youtube/video_search) | [Открыть RU](https://socialhunterlab.com/ru/youtube/video_search)
- **Parameters:**
  - `search_query` (required) — YouTube Search Query
  - `language_code` (optional) — Language
  - `country_code` (optional) — Country (GEO)
  - `sort_by` (optional) — Sort By
  - `upload_time` (optional) — Upload Date
  - `duration` (optional) — Duration
  - `content_type` (optional) — Content Type
  - `features` (optional) — Features
  - `pages` (optional) — Pages to fetch (~20 videos/page)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/youtube/video_search" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"search_query":"ai automation tools","language_code":"en","format":"json"}'
```

### 2. YouTube Related & Recommended Videos
*RU:* Похожие и рекомендованные видео YouTube

Extract YouTube's live 'Up Next' recommended videos graph for any video_id into Excel (XLSX), CSV, and JSON — even though Google deprecated relatedToVideoId in the official YouTube Data API.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/youtube/related_videos`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/youtube/related_videos`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/youtube/related_videos) | [Открыть RU](https://socialhunterlab.com/ru/youtube/related_videos)
- **Parameters:**
  - `video_id` (required) — Seed YouTube Video URL or Video ID
  - `pages` (optional) — Pages to fetch (~20 videos/page)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/youtube/related_videos" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"video_id":"dQw4w9WgXcQ","pages":"1","format":"json"}'
```

### 3. YouTube Search Autocomplete & SEO Keywords
*RU:* Поисковые подсказки YouTube (SEO-семантика)

Harvest live YouTube search autocomplete suggestions for any seed keyword across 30+ countries and languages into Excel (XLSX), CSV, and JSON — real viewer demand for titles, tags, and content calendars.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/youtube/search_suggestions`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/youtube/search_suggestions`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/youtube/search_suggestions) | [Открыть RU](https://socialhunterlab.com/ru/youtube/search_suggestions)
- **Parameters:**
  - `keyword` (required) — Seed Keyword
  - `language` (optional) — Language (20 languages)
  - `region` (optional) — Region / GEO (31 countries)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/youtube/search_suggestions" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword":"Rick Astley","language":"en","format":"json"}'
```

### 4. YouTube Shorts Search
*RU:* Поиск YouTube Shorts

Discover and export trending YouTube Shorts by keyword across 30+ countries into Excel (XLSX), CSV, and JSON — with upload-date filters, view counts, channel names, and direct Shorts URLs from $0.005.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/youtube/shorts_search`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/youtube/shorts_search`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/youtube/shorts_search) | [Открыть RU](https://socialhunterlab.com/ru/youtube/shorts_search)
- **Parameters:**
  - `search_query` (required) — Shorts Search Query
  - `language_code` (optional) — Language
  - `country_code` (optional) — Country (GEO)
  - `sort_by` (optional) — Sort By
  - `upload_time` (optional) — Upload Date
  - `filter_mixed_content` (optional) — Filter Mixed Content
  - `pages` (optional) — Pages to fetch (~20 Shorts/page)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/youtube/shorts_search" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"search_query":"gadget unboxing","language_code":"en","format":"json"}'
```

### 5. YouTube Channel Search
*RU:* Поиск YouTube-каналов по нише

Discover niche YouTube channels by keyword and export titles, @handles, subscriber counts, descriptions, permanent UC channel_ids, and URLs straight into Excel, CSV, or JSON with zero API quotas.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/youtube/search_channels`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/youtube/search_channels`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/youtube/search_channels) | [Открыть RU](https://socialhunterlab.com/ru/youtube/search_channels)
- **Parameters:**
  - `keyword` (required) — Keyword / Niche
  - `pages` (optional) — Pages to fetch (~20 channels/page)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/youtube/search_channels" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword":"Rick Astley","pages":"1","format":"json"}'
```

### 6. YouTube Channel Profile & Analytics
*RU:* Паспорт YouTube-канала (аналитика и контакты)

Extract complete YouTube channel metadata by channel_id into Excel (XLSX), CSV, and JSON — including subscribers, total views, video count, country, creation date, verification status, and public business_email.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/youtube/channel_info`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/youtube/channel_info`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/youtube/channel_info) | [Открыть RU](https://socialhunterlab.com/ru/youtube/channel_info)
- **Parameters:**
  - `channel_id` (required) — YouTube Channel IDs (UC...), @handles or URLs (one per line, up to 1,000)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/youtube/channel_info" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel_id":"UCXuqSBlHAE6Xw-yeJA0Tunw","format":"json"}'
```

### 7. YouTube Channel Videos Exporter (up to 1,500+)
*RU:* Все видео YouTube-канала (до 1 500+ роликов)

Export the complete long-form video catalog of any YouTube channel by channel_id into Excel (XLSX), CSV, and JSON — capturing titles, views, duration, publish dates, video_ids, and URLs with zero API quotas.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/youtube/channel_videos`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/youtube/channel_videos`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/youtube/channel_videos) | [Открыть RU](https://socialhunterlab.com/ru/youtube/channel_videos)
- **Parameters:**
  - `channel_id` (required) — Channel ID (UC...), @handle or YouTube Channel URL
  - `language_code` (optional) — Language
  - `country_code` (optional) — Country / GEO
  - `pages` (optional) — Pages to fetch (~30 videos/page)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/youtube/channel_videos" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel_id":"UCJHBJ7F-nAIlMGolm0Hu4vg","language_code":"en","format":"json"}'
```

### 8. YouTube Channel Shorts Exporter (up to 1,500+)
*RU:* Все YouTube Shorts канала (до 1 500+ Shorts)

Extract every Short published by any YouTube channel (by channel_id) into Excel (XLSX), CSV, and JSON — capturing titles, live view counts, video_ids, and clickable Shorts URLs without API quotas.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/youtube/channel_shorts`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/youtube/channel_shorts`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/youtube/channel_shorts) | [Открыть RU](https://socialhunterlab.com/ru/youtube/channel_shorts)
- **Parameters:**
  - `channel_id` (required) — Channel ID (UC...), @handle or YouTube Channel URL
  - `pages` (optional) — Pages to fetch (~30 Shorts/page)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/youtube/channel_shorts" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel_id":"UCuAXFkgsw1L7xaCfnd5JJOw","pages":"1","format":"json"}'
```

### 9. YouTube Channel Community Posts Scraper
*RU:* Посты вкладки «Сообщество» YouTube-канала

Extract posts, announcements, and polls from any YouTube channel's Community tab into Excel (XLSX), CSV, and JSON — capturing full text, likes, comments, and dates even though the official YouTube API omits them.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/youtube/channel_posts`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/youtube/channel_posts`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/youtube/channel_posts) | [Открыть RU](https://socialhunterlab.com/ru/youtube/channel_posts)
- **Parameters:**
  - `channel_id` (required) — Channel ID (UC...), @handle or YouTube Channel URL
  - `language_code` (optional) — Language
  - `country_code` (optional) — Country / GEO
  - `pages` (optional) — Pages to fetch (~20 posts/page)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/youtube/channel_posts" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel_id":"UCkRfArvrzheW2E7b6SVT7vQ","language_code":"en","format":"json"}'
```

### 10. YouTube Video Detail, Stats & SEO Tags
*RU:* Карточка видео YouTube (аналитика и теги)

Pull hidden video tags, category, live views, likes, comments, duration, and exact publish date for any YouTube video_id into Excel (XLSX), CSV, or JSON — no VidIQ extension or Google API key needed.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/youtube/video_detail`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/youtube/video_detail`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/youtube/video_detail) | [Открыть RU](https://socialhunterlab.com/ru/youtube/video_detail)
- **Parameters:**
  - `video_id` (required) — YouTube Video URLs or Video IDs (one per line, up to 1,000)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/youtube/video_detail" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"video_id":"dQw4w9WgXcQ","format":"json"}'
```

### 11. YouTube Video Comments Scraper (up to 1,000+)
*RU:* Комментарии под видео YouTube (до 1 000+ шт.)

Export thousands of comments from any YouTube video or Short by video_id into Excel (XLSX), CSV, and JSON — capturing authors, full text, like counts, timestamps, and commenter channel links with zero API quotas.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/youtube/video_comments`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/youtube/video_comments`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/youtube/video_comments) | [Открыть RU](https://socialhunterlab.com/ru/youtube/video_comments)
- **Parameters:**
  - `video_id` (required) — YouTube Video / Shorts URL or Video ID
  - `sort_by` (optional) — Sort Order
  - `language_code` (optional) — Language
  - `pages` (optional) — Pages to fetch (~20 comments/page)
  - `country_code` (optional) — Country (GEO)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/youtube/video_comments" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"video_id":"LuIL5JATZsc","sort_by":"top","format":"json"}'
```

### 12. YouTube & Shorts MP4 Video Downloader (Batch)
*RU:* Скачать видео и Shorts YouTube в MP4 (пакетно)

Get direct MP4 download links for any public YouTube video or Short by video_id alongside available qualities, views, duration, and channel metadata in Excel, CSV, or REST API.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/youtube/video_download`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/youtube/video_download`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/youtube/video_download) | [Открыть RU](https://socialhunterlab.com/ru/youtube/video_download)
- **Parameters:**
  - `video_id` (required) — YouTube Video / Shorts URLs or Video IDs (up to 1,000, one per line)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/youtube/video_download" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"video_id":"dQw4w9WgXcQ","format":"json"}'
```

### 13. YouTube Video & Audio Streams Extractor
*RU:* Медиапотоки и форматы видео YouTube (MP4 / WebM)

Retrieve the complete table of available video and audio-only streams for any YouTube video_id — quality labels, MIME types, exact resolutions, bitrates, and direct stream URLs in JSON, CSV, or Excel.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/youtube/video_streams`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/youtube/video_streams`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/youtube/video_streams) | [Открыть RU](https://socialhunterlab.com/ru/youtube/video_streams)
- **Parameters:**
  - `video_id` (required) — YouTube Video URLs or Video IDs (one per line, up to 1,000)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/youtube/video_streams" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"video_id":"dQw4w9WgXcQ","format":"json"}'
```

### 14. YouTube @Handle to Channel ID Resolver (Dev)
*RU:* Резолвер Channel ID (UC...) YouTube (Dev)

Instantly convert any YouTube @handle, /c/, or /user/ URL into its permanent canonical channel_id (UC...) for downstream scraping and automation pipelines in Excel, CSV, or REST API.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/youtube/dev_channel_id`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/youtube/dev_channel_id`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/youtube/dev_channel_id) | [Открыть RU](https://socialhunterlab.com/ru/youtube/dev_channel_id)
- **Parameters:**
  - `channel_url` (required) — YouTube Channel URL or @handle

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/youtube/dev_channel_id" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel_url":"https://www.youtube.com/@CozyCraftYT","format":"json"}'
```

### 15. YouTube Channel ID to @Handle URL Resolver (Dev)
*RU:* Конвертер Channel ID → @Handle URL YouTube (Dev)

Resolve technical YouTube channel_id (UC...) strings back into human-readable @handle vanity URLs and canonical channel links in Excel, CSV, or JSON without Google API keys.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/youtube/dev_channel_url`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/youtube/dev_channel_url`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/youtube/dev_channel_url) | [Открыть RU](https://socialhunterlab.com/ru/youtube/dev_channel_url)
- **Parameters:**
  - `channel_id` (required) — YouTube Channel ID (UC...)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/youtube/dev_channel_url" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel_id":"UCeu6U67OzJhV1KwBansH3Dg","format":"json"}'
```

---

[← Back to all 10 platforms (142 endpoints)](../../README.md)

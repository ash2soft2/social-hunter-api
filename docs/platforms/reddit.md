# Reddit Scraper & REST API (13 Endpoints)

> Extract structured **Reddit** data into **JSON, CSV, Excel (XLSX), and direct MP4** using [Social Hunter](https://socialhunterlab.com/en/reddit) — Pay-As-You-Go from **$0.005/request**, no monthly subscription, built-in proxies.

- **Web Hub (EN):** https://socialhunterlab.com/en/reddit
- **Веб-хаб (RU):** https://socialhunterlab.com/ru/reddit
- **Public Pricing:** https://socialhunterlab.com/en/pricing
- **API Keys & Live Docs:** https://socialhunterlab.com/en/api-keys

## All 13 Reddit Endpoints

| # | Tool / Module | Endpoint (`POST`) | Price | Free Schema | Web UI |
|---|---|---|---|---|---|
| 1 | **Reddit Posts & Pain-Points Search** | `/api/v1/extract/reddit/search_posts` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/reddit/search_posts) | [EN](https://socialhunterlab.com/en/reddit/search_posts) · [RU](https://socialhunterlab.com/ru/reddit/search_posts) |
| 2 | **Reddit Search Suggestions & Subreddit Finder (Batch)** | `/api/v1/extract/reddit/search_typeahead` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/reddit/search_typeahead) | [EN](https://socialhunterlab.com/en/reddit/search_typeahead) · [RU](https://socialhunterlab.com/ru/reddit/search_typeahead) |
| 3 | **Reddit Popular Viral Feed (with MP4)** | `/api/v1/extract/reddit/popular_feed` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/reddit/popular_feed) | [EN](https://socialhunterlab.com/en/reddit/popular_feed) · [RU](https://socialhunterlab.com/ru/reddit/popular_feed) |
| 4 | **Reddit Home Recommendations Feed (with MP4)** | `/api/v1/extract/reddit/home_feed` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/reddit/home_feed) | [EN](https://socialhunterlab.com/en/reddit/home_feed) · [RU](https://socialhunterlab.com/ru/reddit/home_feed) |
| 5 | **Reddit News Feed Scraper (+ MP4)** | `/api/v1/extract/reddit/news_feed` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/reddit/news_feed) | [EN](https://socialhunterlab.com/en/reddit/news_feed) · [RU](https://socialhunterlab.com/ru/reddit/news_feed) |
| 6 | **Reddit Gaming Feed Scraper (+ MP4)** | `/api/v1/extract/reddit/games_feed` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/reddit/games_feed) | [EN](https://socialhunterlab.com/en/reddit/games_feed) · [RU](https://socialhunterlab.com/ru/reddit/games_feed) |
| 7 | **Reddit Subreddit Feed (HOT / TOP / RISING)** | `/api/v1/extract/reddit/subreddit_posts` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/reddit/subreddit_posts) | [EN](https://socialhunterlab.com/en/reddit/subreddit_posts) · [RU](https://socialhunterlab.com/ru/reddit/subreddit_posts) |
| 8 | **Reddit Subreddit Info & Audience Stats (Batch)** | `/api/v1/extract/reddit/subreddit_info` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/reddit/subreddit_info) | [EN](https://socialhunterlab.com/en/reddit/subreddit_info) · [RU](https://socialhunterlab.com/ru/reddit/subreddit_info) |
| 9 | **Reddit Video Downloader & Post Details (30/call Batch)** | `/api/v1/extract/reddit/post_details` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/reddit/post_details) | [EN](https://socialhunterlab.com/en/reddit/post_details) · [RU](https://socialhunterlab.com/ru/reddit/post_details) |
| 10 | **Reddit Post Comments Tree Scraper** | `/api/v1/extract/reddit/post_comments` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/reddit/post_comments) | [EN](https://socialhunterlab.com/en/reddit/post_comments) · [RU](https://socialhunterlab.com/ru/reddit/post_comments) |
| 11 | **Reddit User Profile & Karma Checker (Batch)** | `/api/v1/extract/reddit/user_profile` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/reddit/user_profile) | [EN](https://socialhunterlab.com/en/reddit/user_profile) · [RU](https://socialhunterlab.com/ru/reddit/user_profile) |
| 12 | **Reddit User Posts & Videos Feed (+ MP4)** | `/api/v1/extract/reddit/user_posts` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/reddit/user_posts) | [EN](https://socialhunterlab.com/en/reddit/user_posts) · [RU](https://socialhunterlab.com/ru/reddit/user_posts) |
| 13 | **Reddit User Comments History Scraper** | `/api/v1/extract/reddit/user_comments` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/reddit/user_comments) | [EN](https://socialhunterlab.com/en/reddit/user_comments) · [RU](https://socialhunterlab.com/ru/reddit/user_comments) |

---

## Endpoint Details & cURL Examples

### 1. Reddit Posts & Pain-Points Search
*RU:* Поиск постов и болей Reddit

Search across all of Reddit by keyword to uncover buyer pain points, brand mentions, and alternative requests — export subreddits, titles, scores, comments, and MP4 links into Excel or REST API from $0.005.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/reddit/search_posts`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/reddit/search_posts`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/reddit/search_posts) | [Открыть RU](https://socialhunterlab.com/ru/reddit/search_posts)
- **Parameters:**
  - `query` (required) — Reddit Search Query
  - `search_type` (optional) — Search Type
  - `sort` (optional) — Sort By
  - `time_range` (optional) — Timeframe
  - `safe_search` (optional) — Safe Search
  - `allow_nsfw` (optional) — Allow NSFW (18+)
  - `language` (optional) — Auto-Translate Feed (Reddit AI, 14 langs — RU/UK unsupported by Reddit)
  - `pages` (optional) — Pages to fetch (~25 posts/page)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/reddit/search_posts" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query":"AI automation tools","search_type":"post","format":"json"}'
```

### 2. Reddit Search Suggestions & Subreddit Finder (Batch)
*RU:* Поисковые подсказки и сабреддиты Reddit (пакетно)

Harvest live Reddit autocomplete suggestions and matching niche subreddits from any seed keyword into Excel (XLSX), CSV, and JSON — ideal for SEO topic discovery and community mapping from $0.005.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/reddit/search_typeahead`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/reddit/search_typeahead`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/reddit/search_typeahead) | [Открыть RU](https://socialhunterlab.com/ru/reddit/search_typeahead)
- **Parameters:**
  - `query` (required) — Keywords (up to 1,000, one per line)
  - `language` (optional) — Auto-Translate Feed (Reddit AI, 14 langs — RU/UK unsupported by Reddit)
  - `safe_search` (optional) — Safe Search
  - `allow_nsfw` (optional) — Allow NSFW

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/reddit/search_typeahead" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query":"python","language":"en-US","format":"json"}'
```

### 3. Reddit Popular Viral Feed (with MP4)
*RU:* Популярная лента Reddit (Popular + MP4)

Extract the global top-voted viral posts and videos from Reddit Popular across any time window (day, week, month, year) into Excel, CSV, and JSON — complete with scores, comments, and MP4 links.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/reddit/popular_feed`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/reddit/popular_feed`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/reddit/popular_feed) | [Открыть RU](https://socialhunterlab.com/ru/reddit/popular_feed)
- **Parameters:**
  - `sort` (optional) — Sort
  - `time` (optional) — Time Window
  - `language` (optional) — Auto-Translate Feed (Reddit AI, 14 langs — RU/UK unsupported by Reddit)
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/reddit/popular_feed" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"sort":"HOT","time":"DAY","format":"json"}'
```

### 4. Reddit Home Recommendations Feed (with MP4)
*RU:* Главная лента рекомендаций Reddit (Home + MP4)

Extract posts from the Reddit Home feed into Excel (XLSX), CSV, and JSON — capturing subreddits, headlines, authors, upvote scores, comment totals, and direct MP4 video links without Reddit OAuth.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/reddit/home_feed`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/reddit/home_feed`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/reddit/home_feed) | [Открыть RU](https://socialhunterlab.com/ru/reddit/home_feed)
- **Parameters:**
  - `sort` (optional) — Sort (API supports BEST only)
  - `language` (optional) — Auto-Translate Feed (Reddit AI, 14 langs — RU/UK unsupported by Reddit)
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/reddit/home_feed" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"sort":"BEST","language":"en-US","format":"json"}'
```

### 5. Reddit News Feed Scraper (+ MP4)
*RU:* Новостная лента Reddit News (+ MP4)

Extract breaking news stories, trending discussions, and audience engagement from the official Reddit News tab into clean Excel (XLSX), CSV, and JSON datasets — no Reddit OAuth app, cookies, or proxies required.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/reddit/news_feed`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/reddit/news_feed`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/reddit/news_feed) | [Открыть RU](https://socialhunterlab.com/ru/reddit/news_feed)
- **Parameters:**
  - `language` (optional) — Auto-Translate Feed (Reddit AI, 14 langs — RU/UK unsupported by Reddit)
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/reddit/news_feed" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"language":"en-US","pages":"1","format":"json"}'
```

### 6. Reddit Gaming Feed Scraper (+ MP4)
*RU:* Игровая лента Reddit Games (+ MP4)

Extract trending gaming discussions, patch reactions, and viral gameplay MP4 clips from the official Reddit Games feed into Excel, CSV, and JSON — with sort, time range, and pagination controls.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/reddit/games_feed`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/reddit/games_feed`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/reddit/games_feed) | [Открыть RU](https://socialhunterlab.com/ru/reddit/games_feed)
- **Parameters:**
  - `sort` (optional) — Sort
  - `time` (optional) — Time Window
  - `language` (optional) — Auto-Translate Feed (Reddit AI, 14 langs — RU/UK unsupported by Reddit)
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/reddit/games_feed" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"sort":"HOT","time":"DAY","format":"json"}'
```

### 7. Reddit Subreddit Feed (HOT / TOP / RISING)
*RU:* Посты сабреддита Reddit (HOT / TOP / RISING)

Export posts from any public Reddit subreddit (HOT, TOP, NEW, RISING) into Excel (XLSX), CSV, and JSON — capturing titles, authors, upvote scores, comment counts, and MP4 video URLs with zero OAuth.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/reddit/subreddit_posts`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/reddit/subreddit_posts`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/reddit/subreddit_posts) | [Открыть RU](https://socialhunterlab.com/ru/reddit/subreddit_posts)
- **Parameters:**
  - `subreddit_name` (required) — Subreddit Name (r/... or URL)
  - `sort` (optional) — Feed Sort
  - `language` (optional) — Auto-Translate Feed (Reddit AI, 14 langs — RU/UK unsupported by Reddit)
  - `pages` (optional) — Pages to fetch (~25 posts/page)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/reddit/subreddit_posts" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"subreddit_name":"SaaS","sort":"HOT","format":"json"}'
```

### 8. Reddit Subreddit Info & Audience Stats (Batch)
*RU:* Аналитика сабреддитов Reddit (пакетно)

Benchmark the real activity of any public subreddit into Excel (XLSX), CSV, and JSON — pulling subscribers, weekly active users (WAU), weekly post volume, NSFW status, creation date, and descriptions.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/reddit/subreddit_info`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/reddit/subreddit_info`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/reddit/subreddit_info) | [Открыть RU](https://socialhunterlab.com/ru/reddit/subreddit_info)
- **Parameters:**
  - `subreddit_name` (required) — Subreddits (up to 1,000, one per line: r/technology or URL)
  - `language` (optional) — Auto-Translate Feed (Reddit AI, 14 langs — RU/UK unsupported by Reddit)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/reddit/subreddit_info" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"subreddit_name":"technology","language":"en-US","format":"json"}'
```

### 9. Reddit Video Downloader & Post Details (30/call Batch)
*RU:* Скачать видео и детали постов Reddit (супер-пакет 30/запрос)

Submit up to 30 Reddit post IDs in a single $0.005 request to get ready-to-download MP4 video links with audio alongside exact scores, upvote_ratio, comment counts, and timestamps in Excel or JSON.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/reddit/post_details`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/reddit/post_details`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/reddit/post_details) | [Открыть RU](https://socialhunterlab.com/ru/reddit/post_details)
- **Parameters:**
  - `post_ids` (required) — Reddit Post URLs or IDs (up to 1,000; 30 posts fetched per 1 step!)
  - `language` (optional) — Auto-Translate Feed (Reddit AI, 14 langs — RU/UK unsupported by Reddit)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/reddit/post_details" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_ids":"t3_1ygue2s\nt3_1yh219n","language":"en-US","format":"json"}'
```

### 10. Reddit Post Comments Tree Scraper
*RU:* Комментарии под постом Reddit (древо дискуссии)

Export full comment threads from any Reddit post by post_id into Excel (XLSX), CSV, and JSON — preserving reply nesting depth, upvote scores, authors, timestamps, and permalinks with zero Reddit API keys.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/reddit/post_comments`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/reddit/post_comments`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/reddit/post_comments) | [Открыть RU](https://socialhunterlab.com/ru/reddit/post_comments)
- **Parameters:**
  - `post_id` (required) — Reddit Post URL or Post ID (t3_...)
  - `sort_type` (optional) — Comment Sort
  - `language` (optional) — Auto-Translate Feed (Reddit AI, 14 langs — RU/UK unsupported by Reddit)
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/reddit/post_comments" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_id":"t3_1yh219n","sort_type":"CONFIDENCE","format":"json"}'
```

### 11. Reddit User Profile & Karma Checker (Batch)
*RU:* Профили пользователей Reddit (пакетно)

Audit any public Reddit user profile into Excel (XLSX), CSV, and JSON — pulling total karma, post & comment karma breakdown, post/comment counts, trophies, verified status, account creation date, and bio.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/reddit/user_profile`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/reddit/user_profile`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/reddit/user_profile) | [Открыть RU](https://socialhunterlab.com/ru/reddit/user_profile)
- **Parameters:**
  - `username` (required) — Reddit Usernames or URLs (up to 1,000, one per line)
  - `language` (optional) — Auto-Translate Feed (Reddit AI, 14 langs — RU/UK unsupported by Reddit)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/reddit/user_profile" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username":"spez","language":"en-US","format":"json"}'
```

### 12. Reddit User Posts & Videos Feed (+ MP4)
*RU:* Все посты и видео пользователя Reddit (+ MP4)

Extract every public post and video submitted by any Reddit user (by username) into Excel (XLSX), CSV, and JSON — capturing subreddits, titles, scores, comment totals, and direct MP4 links.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/reddit/user_posts`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/reddit/user_posts`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/reddit/user_posts) | [Открыть RU](https://socialhunterlab.com/ru/reddit/user_posts)
- **Parameters:**
  - `username` (required) — Reddit Account (u/username or URL)
  - `sort` (optional) — Sort (NEW / HOT — API limit)
  - `language` (optional) — Auto-Translate Feed (Reddit AI, 14 langs — RU/UK unsupported by Reddit)
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/reddit/user_posts" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username":"spez","sort":"NEW","format":"json"}'
```

### 13. Reddit User Comments History Scraper
*RU:* Все комментарии пользователя Reddit

Scrape any public Reddit user's complete comment history by username into Excel (XLSX), CSV, and JSON — including subreddits, parent post titles, comment text, upvote scores, and timestamps.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/reddit/user_comments`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/reddit/user_comments`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/reddit/user_comments) | [Открыть RU](https://socialhunterlab.com/ru/reddit/user_comments)
- **Parameters:**
  - `username` (required) — Reddit Account (u/username or URL)
  - `sort` (optional) — Sort
  - `language` (optional) — Auto-Translate Feed (Reddit AI, 14 langs — RU/UK unsupported by Reddit)
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/reddit/user_comments" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username":"spez","sort":"NEW","format":"json"}'
```

---

[← Back to all 10 platforms (142 endpoints)](../../README.md)

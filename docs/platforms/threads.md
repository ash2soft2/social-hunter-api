# Threads Scraper & REST API (7 Endpoints)

> Extract structured **Threads** data into **JSON, CSV, Excel (XLSX), and direct MP4** using [Social Hunter](https://socialhunterlab.com/en/threads) — Pay-As-You-Go from **$0.005/request**, no monthly subscription, built-in proxies.

- **Web Hub (EN):** https://socialhunterlab.com/en/threads
- **Веб-хаб (RU):** https://socialhunterlab.com/ru/threads
- **Public Pricing:** https://socialhunterlab.com/en/pricing
- **API Keys & Live Docs:** https://socialhunterlab.com/en/api-keys

## All 7 Threads Endpoints

| # | Tool / Module | Endpoint (`POST`) | Price | Free Schema | Web UI |
|---|---|---|---|---|---|
| 1 | **Threads Creators & Accounts Search (Batch)** | `/api/v1/extract/threads/search_profiles` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/threads/search_profiles) | [EN](https://socialhunterlab.com/en/threads/search_profiles) · [RU](https://socialhunterlab.com/ru/threads/search_profiles) |
| 2 | **Threads User Profiles Scraper (Batch)** | `/api/v1/extract/threads/user_profile` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/threads/user_profile) | [EN](https://socialhunterlab.com/en/threads/user_profile) · [RU](https://socialhunterlab.com/ru/threads/user_profile) |
| 3 | **Threads User Posts & Videos (Batch + MP4)** | `/api/v1/extract/threads/user_posts` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/threads/user_posts) | [EN](https://socialhunterlab.com/en/threads/user_posts) · [RU](https://socialhunterlab.com/ru/threads/user_posts) |
| 4 | **Threads User Reposts Feed (Batch + MP4)** | `/api/v1/extract/threads/user_reposts` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/threads/user_reposts) | [EN](https://socialhunterlab.com/en/threads/user_reposts) · [RU](https://socialhunterlab.com/ru/threads/user_reposts) |
| 5 | **Threads User Replies History (Batch)** | `/api/v1/extract/threads/user_replies` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/threads/user_replies) | [EN](https://socialhunterlab.com/en/threads/user_replies) · [RU](https://socialhunterlab.com/ru/threads/user_replies) |
| 6 | **Threads Video Downloader & Post Details (Batch + MP4)** | `/api/v1/extract/threads/post_detail` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/threads/post_detail) | [EN](https://socialhunterlab.com/en/threads/post_detail) · [RU](https://socialhunterlab.com/ru/threads/post_detail) |
| 7 | **Threads Post Comments & Replies Scraper (+ MP4)** | `/api/v1/extract/threads/post_comments` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/threads/post_comments) | [EN](https://socialhunterlab.com/en/threads/post_comments) · [RU](https://socialhunterlab.com/ru/threads/post_comments) |

---

## Endpoint Details & cURL Examples

### 1. Threads Creators & Accounts Search (Batch)
*RU:* Поиск блогеров и аккаунтов Threads (пакетно)

Find creators, founders, and brand accounts on Meta Threads by keyword — export @username, full name, user_id, follower count, verification badge, and privacy status into Excel, CSV, or JSON.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/threads/search_profiles`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/threads/search_profiles`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/threads/search_profiles) | [Открыть RU](https://socialhunterlab.com/ru/threads/search_profiles)
- **Parameters:**
  - `query` (required) — Keywords or names to search Threads profiles (up to 1,000, one per line)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/threads/search_profiles" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query":"tech","format":"json"}'
```

### 2. Threads User Profiles Scraper (Batch)
*RU:* Профили пользователей Threads (пакетно)

Extract complete public profile data from Meta Threads by @username into Excel (XLSX), CSV, and JSON — including live follower count, internal user_id, verified status, bio copy, and external bio_link.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/threads/user_profile`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/threads/user_profile`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/threads/user_profile) | [Открыть RU](https://socialhunterlab.com/ru/threads/user_profile)
- **Parameters:**
  - `username` (required) — Threads Handles, Profile URLs or User IDs (up to 1,000, one per line)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/threads/user_profile" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username":"zuck","format":"json"}'
```

### 3. Threads User Posts & Videos (Batch + MP4)
*RU:* Посты и видео профиля Threads (пакетно + MP4)

Extract public post feeds from any Meta Threads creator into Excel (XLSX), CSV, and JSON — complete with post text, likes, replies, reposts, quotes, timestamps, and direct HD MP4 download links.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/threads/user_posts`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/threads/user_posts`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/threads/user_posts) | [Открыть RU](https://socialhunterlab.com/ru/threads/user_posts)
- **Parameters:**
  - `user_id` (required) — Threads Profiles (@handle, URL or User ID — up to 1,000, one per line)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/threads/user_posts" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id":"zuck","format":"json"}'
```

### 4. Threads User Reposts Feed (Batch + MP4)
*RU:* Репосты профиля Threads (пакетно + MP4)

Export every repost from any public Meta Threads profile by user_id into Excel (XLSX), CSV, and JSON — uncover the exact posts, creators, and brands amplified by competitors or industry leaders.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/threads/user_reposts`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/threads/user_reposts`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/threads/user_reposts) | [Открыть RU](https://socialhunterlab.com/ru/threads/user_reposts)
- **Parameters:**
  - `user_id` (required) — Threads Profiles (@handle, URL or User ID — up to 1,000)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/threads/user_reposts" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id":"zuck","format":"json"}'
```

### 5. Threads User Replies History (Batch)
*RU:* Ответы и диалоги профиля Threads (пакетно)

Extract any public Meta Threads user's reply history by user_id into Excel (XLSX), CSV, and JSON — see which conversations competitors and KOLs join and which replies drive the highest engagement.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/threads/user_replies`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/threads/user_replies`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/threads/user_replies) | [Открыть RU](https://socialhunterlab.com/ru/threads/user_replies)
- **Parameters:**
  - `user_id` (required) — Threads Profiles (@handle, URL or User ID — up to 1,000)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/threads/user_replies" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id":"zuck","format":"json"}'
```

### 6. Threads Video Downloader & Post Details (Batch + MP4)
*RU:* Скачать видео и детали поста Threads (пакетно + MP4)

Paste any public Meta Threads post URL to extract direct no-watermark HD MP4 video download links along with full post metrics (likes, replies, reposts, quotes, and post_id) in Excel, CSV, or JSON.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/threads/post_detail`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/threads/post_detail`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/threads/post_detail) | [Открыть RU](https://socialhunterlab.com/ru/threads/post_detail)
- **Parameters:**
  - `url` (required) — Threads Post/Video URLs or shortcodes (up to 1,000, one per line)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/threads/post_detail" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.threads.net/@zuck/post/Dgps-VkkfXs","format":"json"}'
```

### 7. Threads Post Comments & Replies Scraper (+ MP4)
*RU:* Комментарии под постом Threads (+ MP4)

Export reply threads under any public Meta Threads post by post_id into Excel (XLSX), CSV, and JSON — capturing authors, full text, likes, replies, reposts, quotes, and MP4 video links.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/threads/post_comments`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/threads/post_comments`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/threads/post_comments) | [Открыть RU](https://socialhunterlab.com/ru/threads/post_comments)
- **Parameters:**
  - `post_id` (required) — Threads Post URL or numeric Post ID

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/threads/post_comments" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_id":"4046963537985271276","format":"json"}'
```

---

[← Back to all 10 platforms (142 endpoints)](../../README.md)

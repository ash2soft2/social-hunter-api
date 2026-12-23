# X (Twitter) Scraper & REST API (13 Endpoints)

> Extract structured **X (Twitter)** data into **JSON, CSV, Excel (XLSX), and direct MP4** using [Social Hunter](https://socialhunterlab.com/en/twitter) — Pay-As-You-Go from **$0.005/request**, no monthly subscription, built-in proxies.

- **Web Hub (EN):** https://socialhunterlab.com/en/twitter
- **Веб-хаб (RU):** https://socialhunterlab.com/ru/twitter
- **Public Pricing:** https://socialhunterlab.com/en/pricing
- **API Keys & Live Docs:** https://socialhunterlab.com/en/api-keys

## All 13 X (Twitter) Endpoints

| # | Tool / Module | Endpoint (`POST`) | Price | Free Schema | Web UI |
|---|---|---|---|---|---|
| 1 | **X (Twitter) Posts & Trends Search** | `/api/v1/extract/twitter/search_posts` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/twitter/search_posts) | [EN](https://socialhunterlab.com/en/twitter/search_posts) · [RU](https://socialhunterlab.com/ru/twitter/search_posts) |
| 2 | **X (Twitter) Communities Search** | `/api/v1/extract/twitter/search_communities` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/twitter/search_communities) | [EN](https://socialhunterlab.com/en/twitter/search_communities) · [RU](https://socialhunterlab.com/ru/twitter/search_communities) |
| 3 | **X Community Posts & Timeline** | `/api/v1/extract/twitter/community_timeline` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/twitter/community_timeline) | [EN](https://socialhunterlab.com/en/twitter/community_timeline) · [RU](https://socialhunterlab.com/ru/twitter/community_timeline) |
| 4 | **X (Twitter) Profile Posts** | `/api/v1/extract/twitter/user_posts` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/twitter/user_posts) | [EN](https://socialhunterlab.com/en/twitter/user_posts) · [RU](https://socialhunterlab.com/ru/twitter/user_posts) |
| 5 | **X (Twitter) User Profiles (Batch)** | `/api/v1/extract/twitter/user_profile` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/twitter/user_profile) | [EN](https://socialhunterlab.com/en/twitter/user_profile) · [RU](https://socialhunterlab.com/ru/twitter/user_profile) |
| 6 | **X Account Country & About Transparency** | `/api/v1/extract/twitter/user_about` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/twitter/user_about) | [EN](https://socialhunterlab.com/en/twitter/user_about) · [RU](https://socialhunterlab.com/ru/twitter/user_about) |
| 7 | **X (Twitter) Profile Media (Photos & MP4)** | `/api/v1/extract/twitter/user_media` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/twitter/user_media) | [EN](https://socialhunterlab.com/en/twitter/user_media) · [RU](https://socialhunterlab.com/ru/twitter/user_media) |
| 8 | **X (Twitter) Organization Affiliates** | `/api/v1/extract/twitter/user_affiliates` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/twitter/user_affiliates) | [EN](https://socialhunterlab.com/en/twitter/user_affiliates) · [RU](https://socialhunterlab.com/ru/twitter/user_affiliates) |
| 9 | **X (Twitter) List Members** | `/api/v1/extract/twitter/list_members` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/twitter/list_members) | [EN](https://socialhunterlab.com/en/twitter/list_members) · [RU](https://socialhunterlab.com/ru/twitter/list_members) |
| 10 | **X (Twitter) List Followers** | `/api/v1/extract/twitter/list_followers` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/twitter/list_followers) | [EN](https://socialhunterlab.com/en/twitter/list_followers) · [RU](https://socialhunterlab.com/ru/twitter/list_followers) |
| 11 | **X (Twitter) Tweet Analytics & Detail (Batch)** | `/api/v1/extract/twitter/tweet_detail` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/twitter/tweet_detail) | [EN](https://socialhunterlab.com/en/twitter/tweet_detail) · [RU](https://socialhunterlab.com/ru/twitter/tweet_detail) |
| 12 | **X (Twitter) Tweet Comments & Thread** | `/api/v1/extract/twitter/post_comments` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/twitter/post_comments) | [EN](https://socialhunterlab.com/en/twitter/post_comments) · [RU](https://socialhunterlab.com/ru/twitter/post_comments) |
| 13 | **X (Twitter) Tweet Retweeters List** | `/api/v1/extract/twitter/retweet_users` | $0.005 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/twitter/retweet_users) | [EN](https://socialhunterlab.com/en/twitter/retweet_users) · [RU](https://socialhunterlab.com/ru/twitter/retweet_users) |

---

## Endpoint Details & cURL Examples

### 1. X (Twitter) Posts & Trends Search
*RU:* Поиск постов и трендов X (Twitter)

Extract X (Twitter) search results by keyword, hashtag, or search operator into Excel (XLSX), CSV, and JSON — with Top/Latest modes, language filtering, views, likes, retweets, and MP4 links from $0.005/page.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/twitter/search_posts`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/twitter/search_posts`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/twitter/search_posts) | [Открыть RU](https://socialhunterlab.com/ru/twitter/search_posts)
- **Parameters:**
  - `keyword` (required) — X (Twitter) Search Query or Hashtag
  - `search_type` (optional) — Search Tab
  - `post_lang` (optional) — Post Language
  - `pages` (optional) — Pages to fetch (~20 tweets/page)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/twitter/search_posts" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword":"AI agents","search_type":"Top","format":"json"}'
```

### 2. X (Twitter) Communities Search
*RU:* Поиск сообществ X (Communities)

Discover active X (Twitter) Communities by keyword and export names, topics, member counts, NSFW status, community_ids, and URLs straight into Excel, CSV, or JSON from $0.005/page.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/twitter/search_communities`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/twitter/search_communities`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/twitter/search_communities) | [Открыть RU](https://socialhunterlab.com/ru/twitter/search_communities)
- **Parameters:**
  - `keyword` (required) — Community Keyword
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/twitter/search_communities" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword":"AI","pages":"1","format":"json"}'
```

### 3. X Community Posts & Timeline
*RU:* Посты сообщества X (Community Feed)

Extract posts and MP4 videos from any public X (Twitter) Community by community_id into Excel (XLSX), CSV, and JSON — including views, likes, retweets, and replies without paying $200+/mo for X API.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/twitter/community_timeline`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/twitter/community_timeline`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/twitter/community_timeline) | [Открыть RU](https://socialhunterlab.com/ru/twitter/community_timeline)
- **Parameters:**
  - `community_id` (required) — X Community URL or Community ID
  - `ranking` (optional) — Feed Ranking
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/twitter/community_timeline" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"community_id":"1493290339532222469","ranking":"example","format":"json"}'
```

### 4. X (Twitter) Profile Posts
*RU:* Посты профиля X (Twitter)

Export the full tweet timeline of any public X (Twitter) profile by screen_name into Excel (XLSX), CSV, and JSON — capturing text, language, views, likes, retweets, replies, and MP4 video links without X API fees.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/twitter/user_posts`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/twitter/user_posts`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/twitter/user_posts) | [Открыть RU](https://socialhunterlab.com/ru/twitter/user_posts)
- **Parameters:**
  - `screen_name` (required) — X (Twitter) Handle or Profile URL
  - `pages` (optional) — Pages to fetch (~20 tweets/page)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/twitter/user_posts" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"screen_name":"elonmusk","pages":"1","format":"json"}'
```

### 5. X (Twitter) User Profiles (Batch)
*RU:* Профили аккаунтов X (пакетный)

Extract complete profile metadata for any public X (Twitter) account by screen_name into Excel (XLSX), CSV, and JSON — followers, following, tweets, rest_id, creation date, verified badge, and bio from $0.005.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/twitter/user_profile`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/twitter/user_profile`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/twitter/user_profile) | [Открыть RU](https://socialhunterlab.com/ru/twitter/user_profile)
- **Parameters:**
  - `screen_name` (required) — X Accounts (@handle or URLs, one per line, up to 1,000)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/twitter/user_profile" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"screen_name":"elonmusk","format":"json"}'
```

### 6. X Account Country & About Transparency
*RU:* Страна и прозрачность аккаунта X

Inspect trust and transparency metadata for any public X (Twitter) account by screen_name — country, source, organization affiliation, username_changes count, and verified status in Excel or JSON.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/twitter/user_about`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/twitter/user_about`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/twitter/user_about) | [Открыть RU](https://socialhunterlab.com/ru/twitter/user_about)
- **Parameters:**
  - `screen_name` (required) — X Accounts (@handle or URLs, one per line, up to 1,000)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/twitter/user_about" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"screen_name":"elonmusk","format":"json"}'
```

### 7. X (Twitter) Profile Media (Photos & MP4)
*RU:* Медиа-посты профиля X (Фото и MP4)

Export every photo, GIF, and HD MP4 video from any public X (Twitter) account's Media tab by screen_name into Excel (XLSX), CSV, and JSON — complete with views, likes, dates, and direct media links.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/twitter/user_media`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/twitter/user_media`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/twitter/user_media) | [Открыть RU](https://socialhunterlab.com/ru/twitter/user_media)
- **Parameters:**
  - `screen_name` (required) — X Account (@handle or URL)
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/twitter/user_media" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"screen_name":"elonmusk","pages":"1","format":"json"}'
```

### 8. X (Twitter) Organization Affiliates
*RU:* Команда и аффилиаты бренда X

Extract every verified employee, founder, and sub-brand affiliated with any X (Twitter) Verified Organization by screen_name into Excel (XLSX), CSV, and JSON — including followers, bios, and profile URLs.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/twitter/user_affiliates`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/twitter/user_affiliates`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/twitter/user_affiliates) | [Открыть RU](https://socialhunterlab.com/ru/twitter/user_affiliates)
- **Parameters:**
  - `screen_name` (required) — Organization X Handle
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/twitter/user_affiliates" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"screen_name":"X","pages":"1","format":"json"}'
```

### 9. X (Twitter) List Members
*RU:* Участники списка X (List Members)

Export every account curated inside any public X (Twitter) List by list_id into Excel (XLSX), CSV, and JSON — capturing @screen_name, name, followers, verified status, bio, and profile URL from $0.005.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/twitter/list_members`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/twitter/list_members`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/twitter/list_members) | [Открыть RU](https://socialhunterlab.com/ru/twitter/list_members)
- **Parameters:**
  - `list_id` (required) — X List URL or List ID
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/twitter/list_members" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"list_id":"84839422","pages":"1","format":"json"}'
```

### 10. X (Twitter) List Followers
*RU:* Подписчики списка X (List Followers)

Extract every user following any public X (Twitter) List by list_id into Excel (XLSX), CSV, and JSON — capturing @screen_name, name, follower count, verified status, bio, and profile URL without X API fees.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/twitter/list_followers`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/twitter/list_followers`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/twitter/list_followers) | [Открыть RU](https://socialhunterlab.com/ru/twitter/list_followers)
- **Parameters:**
  - `list_id` (required) — X List URL or List ID
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/twitter/list_followers" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"list_id":"84839422","pages":"1","format":"json"}'
```

### 11. X (Twitter) Tweet Analytics & Detail (Batch)
*RU:* Детальная аналитика твитов X (пакетный)

Extract direct no-watermark HD MP4 download links and complete tweet analytics — views, likes, retweets, bookmarks, quotes, and replies — for any X (Twitter) tweet_id into Excel, CSV, or REST API.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/twitter/tweet_detail`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/twitter/tweet_detail`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/twitter/tweet_detail) | [Открыть RU](https://socialhunterlab.com/ru/twitter/tweet_detail)
- **Parameters:**
  - `tweet_id` (required) — X Tweet URLs or Tweet IDs (one per line, up to 1,000)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/twitter/tweet_detail" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tweet_id":"2130589922134544720","format":"json"}'
```

### 12. X (Twitter) Tweet Comments & Thread
*RU:* Комментарии и тред твита X

Export reply threads under any public X (Twitter) post by tweet_id into Excel (XLSX), CSV, and JSON — capturing authors, full reply text, views, likes, retweets, and timestamps with zero X API fees.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/twitter/post_comments`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/twitter/post_comments`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/twitter/post_comments) | [Открыть RU](https://socialhunterlab.com/ru/twitter/post_comments)
- **Parameters:**
  - `tweet_id` (required) — X Tweet URL or Tweet ID
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/twitter/post_comments" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tweet_id":"2130589922134544720","pages":"1","format":"json"}'
```

### 13. X (Twitter) Tweet Retweeters List
*RU:* Кто ретвитнул пост X (Retweeters)

Export every public account that retweeted any X (Twitter) post by tweet_id into Excel (XLSX), CSV, and JSON — including @screen_name, follower count, verified badge, bio, and profile URL from $0.005.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/twitter/retweet_users`
- **Price:** `$0.005` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/twitter/retweet_users`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/twitter/retweet_users) | [Открыть RU](https://socialhunterlab.com/ru/twitter/retweet_users)
- **Parameters:**
  - `tweet_id` (required) — X Tweet URL or Tweet ID
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/twitter/retweet_users" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tweet_id":"2130589922134544720","pages":"1","format":"json"}'
```

---

[← Back to all 10 platforms (142 endpoints)](../../README.md)

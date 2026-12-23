# LinkedIn Scraper & REST API (8 Endpoints)

> Extract structured **LinkedIn** data into **JSON, CSV, Excel (XLSX), and direct MP4** using [Social Hunter](https://socialhunterlab.com/en/linkedin) — Pay-As-You-Go from **$0.01/request**, no monthly subscription, built-in proxies.

- **Web Hub (EN):** https://socialhunterlab.com/en/linkedin
- **Веб-хаб (RU):** https://socialhunterlab.com/ru/linkedin
- **Public Pricing:** https://socialhunterlab.com/en/pricing
- **API Keys & Live Docs:** https://socialhunterlab.com/en/api-keys

## All 8 LinkedIn Endpoints

| # | Tool / Module | Endpoint (`POST`) | Price | Free Schema | Web UI |
|---|---|---|---|---|---|
| 1 | **LinkedIn Jobs Search & Market Monitor** | `/api/v1/extract/linkedin/search_jobs` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/linkedin/search_jobs) | [EN](https://socialhunterlab.com/en/linkedin/search_jobs) · [RU](https://socialhunterlab.com/ru/linkedin/search_jobs) |
| 2 | **LinkedIn Job Details & Required Skills (Batch)** | `/api/v1/extract/linkedin/job_detail` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/linkedin/job_detail) | [EN](https://socialhunterlab.com/en/linkedin/job_detail) · [RU](https://socialhunterlab.com/ru/linkedin/job_detail) |
| 3 | **LinkedIn People Profile Scraper (Batch)** | `/api/v1/extract/linkedin/user_profile` | $0.02 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/linkedin/user_profile) | [EN](https://socialhunterlab.com/en/linkedin/user_profile) · [RU](https://socialhunterlab.com/ru/linkedin/user_profile) |
| 4 | **LinkedIn Company Profile Scraper (Batch)** | `/api/v1/extract/linkedin/company_profile` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/linkedin/company_profile) | [EN](https://socialhunterlab.com/en/linkedin/company_profile) · [RU](https://socialhunterlab.com/ru/linkedin/company_profile) |
| 5 | **LinkedIn User Posts & Videos (Batch + MP4)** | `/api/v1/extract/linkedin/user_posts` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/linkedin/user_posts) | [EN](https://socialhunterlab.com/en/linkedin/user_posts) · [RU](https://socialhunterlab.com/ru/linkedin/user_posts) |
| 6 | **LinkedIn Company Posts & Videos Feed (MP4)** | `/api/v1/extract/linkedin/company_posts` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/linkedin/company_posts) | [EN](https://socialhunterlab.com/en/linkedin/company_posts) · [RU](https://socialhunterlab.com/ru/linkedin/company_posts) |
| 7 | **LinkedIn Post & Article Details (Batch + MP4)** | `/api/v1/extract/linkedin/post_detail` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/linkedin/post_detail) | [EN](https://socialhunterlab.com/en/linkedin/post_detail) · [RU](https://socialhunterlab.com/ru/linkedin/post_detail) |
| 8 | **LinkedIn Post Comments Scraper (Lead Gen)** | `/api/v1/extract/linkedin/post_comments` | $0.01 | [JSON Schema](https://socialhunterlab.com/api/v1/schema/linkedin/post_comments) | [EN](https://socialhunterlab.com/en/linkedin/post_comments) · [RU](https://socialhunterlab.com/ru/linkedin/post_comments) |

---

## Endpoint Details & cURL Examples

### 1. LinkedIn Jobs Search & Market Monitor
*RU:* Поиск вакансий LinkedIn (30+ стран и фильтры)

Extract live LinkedIn job listings across 31 countries into Excel (XLSX), CSV, and JSON — with full support for remote/hybrid, experience level, job type, Easy Apply, and under-10-applicants filters with zero cookies.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/linkedin/search_jobs`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/linkedin/search_jobs`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/linkedin/search_jobs) | [Открыть RU](https://socialhunterlab.com/ru/linkedin/search_jobs)
- **Parameters:**
  - `keywords` (optional) — Job Keywords / Stack
  - `geo_code` (optional) — Country / Region (30+ GEO)
  - `date_posted` (optional) — Date Posted
  - `onsite_remotes` (optional) — Workplace Type
  - `experience_levels` (optional) — Experience Level
  - `job_types` (optional) — Job Type
  - `sort_by` (optional) — Sort By
  - `easy_apply` (optional) — Easy Apply Filter
  - `under_10_applicants` (optional) — Applicant Count
  - `pages` (optional) — Pages to fetch (25/page)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/linkedin/search_jobs" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keywords":"data analyst","geo_code":"92000000","format":"json"}'
```

### 2. LinkedIn Job Details & Required Skills (Batch)
*RU:* Карточка вакансии LinkedIn и навыки (пакетно)

Extract complete structured metadata from any LinkedIn job posting URL into Excel, CSV, or JSON — salary ranges, required skills, remote/hybrid status, applicant counts, and employment type with zero cookies.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/linkedin/job_detail`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/linkedin/job_detail`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/linkedin/job_detail) | [Открыть RU](https://socialhunterlab.com/ru/linkedin/job_detail)
- **Parameters:**
  - `url` (required) — LinkedIn Job URLs or Job IDs (up to 1,000, one per line)
  - `include_skills` (optional) — Include Required Skills

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/linkedin/job_detail" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.linkedin.com/jobs/view/4496257917/","include_skills":"true","format":"json"}'
```

### 3. LinkedIn People Profile Scraper (Batch)
*RU:* Профили специалистов LinkedIn (пакетно)

Enrich B2B lead lists from public LinkedIn profile URLs (/in/) into Excel, CSV, and JSON — extracting name, current position, company, location, country, followers, connections, and About bio with zero cookies.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/linkedin/user_profile`
- **Price:** `$0.02` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/linkedin/user_profile`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/linkedin/user_profile) | [Открыть RU](https://socialhunterlab.com/ru/linkedin/user_profile)
- **Parameters:**
  - `url` (required) — LinkedIn Profile URLs or usernames (up to 1,000, one per line)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/linkedin/user_profile" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.linkedin.com/in/williamhgates/","format":"json"}'
```

### 4. LinkedIn Company Profile Scraper (Batch)
*RU:* Профили компаний LinkedIn (пакетно)

Extract structured B2B firmographics from any public LinkedIn company page into Excel, CSV, or JSON — industry, company size, employee count, followers, headquarters, and website with zero cookies.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/linkedin/company_profile`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/linkedin/company_profile`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/linkedin/company_profile) | [Открыть RU](https://socialhunterlab.com/ru/linkedin/company_profile)
- **Parameters:**
  - `url` (required) — LinkedIn Company URLs or slugs (up to 1,000, one per line)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/linkedin/company_profile" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.linkedin.com/company/microsoft/","format":"json"}'
```

### 5. LinkedIn User Posts & Videos (Batch + MP4)
*RU:* Посты и видео профиля LinkedIn (пакетно + MP4)

Extract public posts, activity, and MP4 videos from any LinkedIn personal profile (/in/) into Excel (XLSX), CSV, and JSON — including likes, comments, shares, and timestamps with zero cookies.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/linkedin/user_posts`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/linkedin/user_posts`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/linkedin/user_posts) | [Открыть RU](https://socialhunterlab.com/ru/linkedin/user_posts)
- **Parameters:**
  - `url` (required) — LinkedIn Profile URLs (up to 1,000; 20 latest items per profile)
  - `type` (optional) — Activity Tab

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/linkedin/user_posts" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.linkedin.com/in/williamhgates/","type":"posts","format":"json"}'
```

### 6. LinkedIn Company Posts & Videos Feed (MP4)
*RU:* Посты и видео компании LinkedIn (с MP4)

Extract public updates, announcements, and MP4 videos from any LinkedIn company page into Excel (XLSX), CSV, and JSON — capturing likes, comments, shares, and timestamps with zero LinkedIn cookies.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/linkedin/company_posts`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/linkedin/company_posts`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/linkedin/company_posts) | [Открыть RU](https://socialhunterlab.com/ru/linkedin/company_posts)
- **Parameters:**
  - `url` (required) — LinkedIn Company URL or slug
  - `sort_by` (optional) — Sort By
  - `pages` (optional) — Pages to fetch (10/page)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/linkedin/company_posts" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.linkedin.com/company/microsoft/","sort_by":"top","format":"json"}'
```

### 7. LinkedIn Post & Article Details (Batch + MP4)
*RU:* Детали постов и статей LinkedIn (пакетно + MP4)

Paste any public LinkedIn post or Pulse article URL to extract author name, title, full copy, hashtags, likes, comments, and direct MP4 video download links into Excel, CSV, or JSON without cookies.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/linkedin/post_detail`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/linkedin/post_detail`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/linkedin/post_detail) | [Открыть RU](https://socialhunterlab.com/ru/linkedin/post_detail)
- **Parameters:**
  - `url` (required) — LinkedIn Post or Pulse Article URLs (up to 1,000, one per line)

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/linkedin/post_detail" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.linkedin.com/posts/orlenchner_scrapecon-activity-7180537307521769472-oSYN","format":"json"}'
```

### 8. LinkedIn Post Comments Scraper (Lead Gen)
*RU:* Комментарии под постом LinkedIn (B2B-лиды)

Extract every commenter from any public LinkedIn post (by URN) into Excel (XLSX), CSV, and JSON — including names, job headlines, comment copy, reaction counts, and LinkedIn profile URLs without cookies.

- **Endpoint:** `POST https://socialhunterlab.com/api/v1/extract/linkedin/post_comments`
- **Price:** `$0.01` per request (pay-as-you-go)
- **Free Live Schema (no API key):** `GET https://socialhunterlab.com/api/v1/schema/linkedin/post_comments`
- **Web Tool (with free XLSX/CSV/JSON sample):** [Open EN](https://socialhunterlab.com/en/linkedin/post_comments) | [Открыть RU](https://socialhunterlab.com/ru/linkedin/post_comments)
- **Parameters:**
  - `urn` (required) — LinkedIn Post URL or numeric Activity URN
  - `sort_by` (optional) — Sort By
  - `pages` (optional) — Pages to fetch

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/linkedin/post_comments" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"urn":"7267273010393358336","sort_by":"Most relevant","format":"json"}'
```

---

[← Back to all 10 platforms (142 endpoints)](../../README.md)

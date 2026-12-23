# Social Hunter — Social Media Scraper API & Export Toolkit (10 Networks, 142 Endpoints)

> **Pay-As-You-Go Social Media Data Extraction API & Cloud Web UI** for **TikTok, Instagram, Douyin (China), Xiaohongshu (RedNote), YouTube, X/Twitter, Reddit, LinkedIn, Threads, and Telegram** — with native **JSON, CSV, Excel (XLSX), and direct HD MP4** export.

[![Website](https://img.shields.io/badge/Website-socialhunterlab.com-FF4D2D?style=flat-square)](https://socialhunterlab.com/en)
[![Endpoints](https://img.shields.io/badge/Endpoints-142%20Active-18181B?style=flat-square)](https://socialhunterlab.com/en/api-keys)
[![Pricing](https://img.shields.io/badge/Pricing-From%20%240.005%2Freq-16A34A?style=flat-square)](https://socialhunterlab.com/en/pricing)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)

🇷🇺 **Русская версия документации:** [README.ru.md](README.ru.md)

---

## Why Developers & Analysts Use Social Hunter

- **True Pay-As-You-Go ($0/month):** Starts from **$0.005/request**, **$3 minimum top-up (USDT)**, balance never expires, automatic refund on upstream errors.
- **No Proxies or Actors to Maintain:** Managed cloud infrastructure handles anti-bot protection, rotating proxies, and pagination automatically.
- **10 Platforms, 142 Unified Endpoints:** One REST API contract (`/api/v1/extract/{network}/{feature}`) for both Western and Chinese social media (including **21 Douyin** + **6 Xiaohongshu/RedNote** tools with valid `xsec_token` URLs).
- **Native Excel (XLSX), CSV, JSON & Direct MP4:** Download clean spreadsheets or integrate directly into **Python, Node.js, n8n, Make, and AI agents**.
- **Free Schema Inspection:** Test any endpoint's exact JSON structure without an API key via `GET https://socialhunterlab.com/api/v1/schema/{network}/{feature}`.

---

## Supported Platforms (10 Networks · 142 Modules)

| Platform | Endpoints | Starting Price | Links |
|---|---:|---|---|
| **[TikTok](docs/platforms/tiktok.md)** | 31 | $0.005 | [Web Tools](https://socialhunterlab.com/en/tiktok) · [Endpoint Docs](docs/platforms/tiktok.md) |
| **[Douyin (China)](docs/platforms/douyin.md)** | 21 | $0.005 | [Web Tools](https://socialhunterlab.com/en/douyin) · [Endpoint Docs](docs/platforms/douyin.md) |
| **[Instagram](docs/platforms/instagram.md)** | 21 | $0.005 | [Web Tools](https://socialhunterlab.com/en/instagram) · [Endpoint Docs](docs/platforms/instagram.md) |
| **[YouTube](docs/platforms/youtube.md)** | 15 | $0.005 | [Web Tools](https://socialhunterlab.com/en/youtube) · [Endpoint Docs](docs/platforms/youtube.md) |
| **[Telegram](docs/platforms/telegram.md)** | 7 | $0.005 | [Web Tools](https://socialhunterlab.com/en/telegram) · [Endpoint Docs](docs/platforms/telegram.md) |
| **[Xiaohongshu (RedNote)](docs/platforms/xiaohongshu.md)** | 6 | $0.005 | [Web Tools](https://socialhunterlab.com/en/xiaohongshu) · [Endpoint Docs](docs/platforms/xiaohongshu.md) |
| **[LinkedIn](docs/platforms/linkedin.md)** | 8 | $0.01 | [Web Tools](https://socialhunterlab.com/en/linkedin) · [Endpoint Docs](docs/platforms/linkedin.md) |
| **[Reddit](docs/platforms/reddit.md)** | 13 | $0.005 | [Web Tools](https://socialhunterlab.com/en/reddit) · [Endpoint Docs](docs/platforms/reddit.md) |
| **[X (Twitter)](docs/platforms/twitter.md)** | 13 | $0.005 | [Web Tools](https://socialhunterlab.com/en/twitter) · [Endpoint Docs](docs/platforms/twitter.md) |
| **[Threads](docs/platforms/threads.md)** | 7 | $0.005 | [Web Tools](https://socialhunterlab.com/en/threads) · [Endpoint Docs](docs/platforms/threads.md) |

---

## Quickstart (30 Seconds)

### 1. Inspect Any Endpoint Schema for Free (No API Key Required)

```bash
curl "https://socialhunterlab.com/api/v1/schema/tiktok/user_posts"
```

### 2. Run an Extraction via cURL

Get your API key (`sh_live_...`) at [https://socialhunterlab.com/en/api-keys](https://socialhunterlab.com/en/api-keys):

```bash
curl -X POST "https://socialhunterlab.com/api/v1/extract/instagram/hashtag_posts" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "ai", "format": "json"}'
```

### 3. Python Quickstart

Install dependency:

```bash
pip install -r examples/python/requirements.txt
```

```python
from examples.python.social_hunter_client import SocialHunterClient

client = SocialHunterClient(api_key="sh_live_YOUR_KEY")

# Extract TikTok user posts as structured JSON
data = client.extract("tiktok", "user_posts", {"unique_id": "tiktok", "count": "20"})
print(f"Extracted {len(data.get('rows', []))} rows")

# Or download ready-to-open Excel (.xlsx) directly
client.export_file("instagram", "hashtag_posts", {"keyword": "saas"}, "instagram_saas.xlsx", fmt="xlsx")
```

See [examples/python/social_hunter_client.py](examples/python/social_hunter_client.py) and [examples/python/quickstart_examples.py](examples/python/quickstart_examples.py).

### 4. Node.js (Zero Dependencies, Node 18+)

```bash
SH_API_KEY="sh_live_YOUR_KEY" node examples/node/extract.mjs
```

See [examples/node/extract.mjs](examples/node/extract.mjs).

### 5. n8n Automation Workflow

Import [examples/n8n/social-hunter-workflow.json](examples/n8n/social-hunter-workflow.json) directly into **n8n** and set your `Authorization: Bearer sh_live_...` header.

---

## API Reference Overview

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `GET` | `/api/v1/schema/{network}/{feature}` | Public (Free) | Returns exact input fields & real sample JSON response |
| `GET` | `/api/v1/account` | Bearer / `X-API-Key` | Returns current USD balance, key stats & catalog |
| `GET` | `/api/v1/catalog` | Bearer / `X-API-Key` | Lists all 142 active endpoints (optional `?network=tiktok`) |
| `POST` | `/api/v1/extract/{network}/{feature}` | Bearer / `X-API-Key` | Runs extraction and returns JSON, CSV, or XLSX (`format=json\|csv\|xlsx`) |
| `GET` | `/api/v1/tasks/{uid}` | Bearer / `X-API-Key` | Fetches saved task rows & pagination |

---

## Comparison Guides

Looking for a simpler pay-as-you-go alternative to subscription scrapers?

- [Social Hunter vs Apify (No Compute Units, $0/mo)](https://socialhunterlab.com/en/compare/apify-alternative)
- [Social Hunter vs Bright Data (Lightweight Social API)](https://socialhunterlab.com/en/compare/bright-data-alternative)
- [Social Hunter vs SociaVault (Excel, MP4 & China Social)](https://socialhunterlab.com/en/compare/sociavault-alternative)
- [Full Transparent Pricing Calculator](https://socialhunterlab.com/en/pricing)

---

## Links & Support

- **Platform:** [https://socialhunterlab.com/en](https://socialhunterlab.com/en)
- **REST API & Keys:** [https://socialhunterlab.com/en/api-keys](https://socialhunterlab.com/en/api-keys)
- **LLM / AI Agent Directory:** [https://socialhunterlab.com/llms.txt](https://socialhunterlab.com/llms.txt)
- **Contacts & Support:** [https://socialhunterlab.com/en/contacts](https://socialhunterlab.com/en/contacts)

## License

MIT License — see [LICENSE](LICENSE).

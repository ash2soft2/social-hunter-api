/**
 * Social Hunter REST API v1 — Zero-dependency Node.js 18+ example.
 *
 * Free schema test:
 *   node examples/node/extract.mjs
 *
 * Live extraction:
 *   SH_API_KEY="sh_live_YOUR_KEY" node examples/node/extract.mjs
 */

const BASE = "https://socialhunterlab.com";
const API_KEY = (process.env.SH_API_KEY || "").trim();

async function main() {
  // 1. Free public schema check (no API key required)
  const schemaRes = await fetch(`${BASE}/api/v1/schema/tiktok/user_posts`);
  const schema = await schemaRes.json();
  console.log("Free schema tiktok/user_posts OK:", Boolean(schema.ok));

  if (!API_KEY) {
    console.log("Set SH_API_KEY=sh_live_... to run a live extraction.");
    return;
  }

  // 2. Live extraction (returns structured JSON rows)
  const res = await fetch(`${BASE}/api/v1/extract/instagram/hashtag_posts`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${API_KEY}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      keyword: "marketing",
      format: "json",
      sync: true,
    }),
  });

  const data = await res.json();
  if (!res.ok || !data.ok) {
    throw new Error(data.error || `HTTP ${res.status}`);
  }
  console.log(`Extracted ${data.rows?.length || 0} rows. First row:`, data.rows?.[0] || null);
}

main().catch((err) => {
  console.error("Error:", err.message);
  process.exit(1);
});

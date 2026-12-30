---
name: finewisdom-social-research
description: Query live social media & e-commerce data across 22 platforms (Douyin, Xiaohongshu/RedNote, PGY KOL, WeChat Channels & OA, Weibo, Bilibili, Zhihu, Hongguo Short Drama, TikTok, Instagram, YouTube, X, LinkedIn, Facebook, Taobao, JD, 1688) via Finewisdom remote MCP or REST API. Use when conducting brand sentiment monitoring, competitor research, KOL vetting, or 1688/TikTok product sourcing.
---

# Finewisdom Social & E-Commerce Research Skill

## Connection
- **Remote MCP (Recommended)**: `https://finewisdom.top/mcp` (Streamable HTTP, Header `X-FW-Token: <fw_token>`)
- **Scoped Platform MCP**: `https://finewisdom.top/mcp/<platform>` (`xhs`, `douyin`, `pgy`, `ecommerce`, `wechat`, `overseas`, etc.)
- **REST Fallback**: `GET https://finewisdom.top/api?token=<fw_token>&method=<method>&...`
- **Free Signup (20 calls)**: `https://finewisdom.top/console/`
- **Zero-Auth Catalog**: `https://finewisdom.top/catalog.json`

## Standard Workflow (Progressive Discovery)
1. **Discover methods (free)**: Call `search_apis(query=..., platform=...)` to get exact method names and per-call CNY prices.
2. **Inspect schema (free)**: Call `get_api_schema(methods=[...])` to check required parameters and pagination cursors (`page`, `cursor`, `last_buffer`, `page_token`).
3. **Budget before batching**: Tell the user the estimated call count & CNY cost (¥0.1–0.3/call; failed/empty calls auto-refunded) before running multi-page loops.
4. **Execute**: Call `call_api(method=..., params={...})`. Only treat `status == "success"` as valid data.
5. **Respect rate limits**: Keep requests around ≤1 req/sec/IP; back off on HTTP 429.

## Common Research Recipes
- **Xiaohongshu (RedNote) Brand Audit**: `xhs_note_search` → `xhs_note_detail` / `xhs_note_detail_read` → `xhs_note_comments`
- **Pugongying (PGY) KOL Vetting**: `pgy_kol_list` → `pgy_author_info` + `pgy_fans_tags` + `pgy_fans_growth` + `pgy_promotion_cost`
- **Douyin Product & Review Mining**: `douyin_product_keyword_search` → `douyin_product_detail_v4` → `douyin_product_comments`
- **TikTok Shop → 1688 Sourcing**: `tiktok_shop_hot_products` → `item_search_img_1688` → `item_get_1688` + `item_get_company_1688`
- **Hongguo Short Drama Tracking**: `hongguo_toplist` → `hongguo_series_detail`

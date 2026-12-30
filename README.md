# Finewisdom API & Remote MCP Server

> **Unified Social Media & E-Commerce Data API + Progressive Remote MCP Server** — **204 endpoints across 22 platforms** with one token. Pay per successful call (**¥0.1–0.3 CNY / ~$0.014–$0.042 USD**), failed/empty calls auto-refunded, **20 free calls on signup**.
>
> 社媒与电商统一数据接口平台 —— **22 个平台、204 个在线接口**，一个 Token 同时调用 REST 与远程 MCP。按次计费 ¥0.1–0.3，成功才扣费，注册赠 20 次。

[![Website](https://img.shields.io/badge/Website-finewisdom.top-0B4F9E)](https://finewisdom.top)
[![Endpoints](https://img.shields.io/badge/Endpoints-204%20APIs%20%7C%2022%20Platforms-1A7F37)](https://finewisdom.top/api-docs/)
[![Remote MCP](https://img.shields.io/badge/MCP-Progressive%203--Tool%20(%3C3.5KB)-8a2be2)](MCP.md)
[![Pricing](https://img.shields.io/badge/Pricing-Pay%20Per%20Success-FBD914)](https://finewisdom.top/pricing/)
[![Finewisdom MCP server on Glama](https://glama.ai/mcp/connectors/io.github.yy05idiot/finewisdom/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.yy05idiot/finewisdom)

> **Third-Party Benchmark**: [Ranked #1 in Accuracy (91/100) among Xiaohongshu (RedNote) Note API providers on Datacircle](https://datacircle.dev/best-xiaohongshu-note-api/finewisdom-most-accurate)

---

## Why Finewisdom?

- **22 Domestic + Global Platforms in One Token**: Douyin (抖音), Xiaohongshu/RedNote (小红书), **Pugongying KOL (小红书蒲公英)**, Weibo, Bilibili, Zhihu, Kuaishou, **WeChat Channels & Official Accounts (视频号/公众号)**, Toutiao, **Hongguo Short Drama (红果短剧)**, Douban, NetEase Cloud Music, **TikTok & TikTok Shop**, Instagram, YouTube, X/Twitter, **LinkedIn**, **Facebook**, Taobao, JD.com, and **1688 (incl. Reverse Image Search)**.
- **Context-Friendly Progressive MCP (`<3.5 KB`)**: Exposing 200+ tools at once wastes ~100k LLM tokens. Finewisdom's default `https://finewisdom.top/mcp` exposes just **3 bilingual meta-tools** (`search_apis`, `get_api_schema`, `call_api`) — reducing context footprint by **98.4%** — while also offering scoped platform endpoints (`/mcp/xhs`, `/mcp/douyin`, `/mcp/pgy`, `/mcp/ecommerce`, `/mcp/overseas`) and 100% backward-compatible direct tool calls.
- **Zero Maintenance & Zero Subscription**: No cookies, no proxy pools, no signature reverse-engineering. Failed, timed-out, or empty calls are **automatically refunded**.
- **Free Companion Tools**:
  - [No-Login Social/E-Commerce Link ID Parser](https://finewisdom.top/tools/)
  - [6 Free Local Chrome/Edge Scraping Extensions](https://finewisdom.top/plugins/)
  - [Live Daily Platform Health Status](https://finewisdom.top/status/)

---

## Quick Start

### 1. Remote MCP (Claude Code / Cursor / Claude Desktop / Cherry Studio)

**Claude Code (1 command):**
```bash
claude mcp add --transport http finewisdom https://finewisdom.top/mcp --header "X-FW-Token: fw_your_token"
```

**Cursor / Claude Desktop / Cline (`mcp.json`):**
```json
{
  "mcpServers": {
    "finewisdom": {
      "url": "https://finewisdom.top/mcp",
      "headers": {
        "X-FW-Token": "fw_your_token"
      }
    }
  }
}
```
Need only one platform's tools directly? Point `url` to `https://finewisdom.top/mcp/xhs`, `/mcp/douyin`, `/mcp/pgy`, `/mcp/ecommerce`, or `/mcp/all`. See full [MCP Guide](MCP.md).

### 2. REST API (cURL / Python)

1. Sign up at [finewisdom.top/console/](https://finewisdom.top/console/) (email verification → instant `fw_` token + **20 free calls**).
2. Call any endpoint with a single `GET`:

```bash
curl "https://finewisdom.top/api?token=fw_your_token&method=xhs_note_search&keyword=AI&page=1"
```

```python
import requests

resp = requests.get(
    "https://finewisdom.top/api",
    params={"token": "fw_your_token", "method": "douyin_video_comments", "aweme_id": "7624566919911230720", "page": 0},
    timeout=60,
).json()
assert resp["status"] == "success"
print(resp["data"])
```

### 3. Install Ready-Made Agent Skill

Drop [`skills/finewisdom-social-research/SKILL.md`](skills/finewisdom-social-research/SKILL.md) into your Claude Code / Cursor / Antigravity / OpenClaw skills directory to give your agent built-in social & e-commerce research workflows.

---

## Starter Templates & Live Demos

- [`xhs-douyin-brand-monitor`](https://github.com/yy05idiot/xhs-douyin-brand-monitor) — Daily Xiaohongshu + Douyin brand sentiment & competitor monitor (Python CLI + Markdown report)
- [`tiktok-1688-product-scout`](https://github.com/yy05idiot/tiktok-1688-product-scout) — TikTok Shop hot products → 1688 reverse-image supplier & margin scout

---

## 22 Covered Platforms (204 Endpoints)

| Platform | Endpoints | Scoped MCP | Docs | Sample Methods |
|---|---:|---|---|---|
| **抖音** (Douyin) | 36 | `/mcp/douyin` | [Docs](https://finewisdom.top/console/pages/douyin.html) · [EN](https://finewisdom.top/en/pages/douyin.html) | `douyin_author_info`, `douyin_keyword_search`, `douyin_user_search` |
| **小红书** (Xiaohongshu (RedNote)) | 15 | `/mcp/xhs` | [Docs](https://finewisdom.top/console/pages/xhs.html) · [EN](https://finewisdom.top/en/pages/xhs.html) | `xhs_note_comments`, `xhs_note_detail`, `xhs_note_detail_read` |
| **小红书蒲公英** (Xiaohongshu Pugongying (PGY KOL)) | 13 | `/mcp/pgy` | [Docs](https://finewisdom.top/console/pages/pgy.html) · [EN](https://finewisdom.top/en/pages/pgy.html) | `pgy_content_square`, `pgy_kol_list`, `pgy_author_info` |
| **微博** (Weibo) | 7 | `/mcp/weibo` | [Docs](https://finewisdom.top/console/pages/weibo.html) · [EN](https://finewisdom.top/en/pages/weibo.html) | `weibo_hot_search`, `weibo_keyword_search`, `weibo_post_comments` |
| **B站** (Bilibili) | 7 | `/mcp/bilibili` | [Docs](https://finewisdom.top/console/pages/bilibili.html) · [EN](https://finewisdom.top/en/pages/bilibili.html) | `bili_hot_search`, `bili_keyword_search`, `bili_post_comments` |
| **知乎** (Zhihu) | 7 | `/mcp/zhihu` | [Docs](https://finewisdom.top/console/pages/zhihu.html) · [EN](https://finewisdom.top/en/pages/zhihu.html) | `zhihu_hot_list`, `zhihu_keyword_search`, `zhihu_post_comments` |
| **快手** (Kuaishou) | 7 | `/mcp/kuaishou` | [Docs](https://finewisdom.top/console/pages/kuaishou.html) · [EN](https://finewisdom.top/en/pages/kuaishou.html) | `ks_hot_list`, `ks_keyword_search`, `ks_post_comments` |
| **微信视频号** (WeChat Channels) | 7 | `/mcp/shipinhao` | [Docs](https://finewisdom.top/console/pages/shipinhao.html) · [EN](https://finewisdom.top/en/pages/shipinhao.html) | `channels_post_comments`, `channels_post_detail`, `channels_search_in_channel` |
| **微信公众号** (WeChat Official Accounts) | 5 | `/mcp/wechat_mp` | [Docs](https://finewisdom.top/console/pages/wechat_mp.html) · [EN](https://finewisdom.top/en/pages/wechat_mp.html) | `wechat_mp_article_detail`, `wechat_mp_article_stats`, `wechat_mp_article_comments` |
| **今日头条** (Toutiao) | 7 | `/mcp/toutiao` | [Docs](https://finewisdom.top/console/pages/toutiao.html) · [EN](https://finewisdom.top/en/pages/toutiao.html) | `toutiao_hot`, `toutiao_article_detail`, `toutiao_video_detail` |
| **红果短剧** (Hongguo Short Drama) | 4 | `/mcp/hongguo` | [Docs](https://finewisdom.top/console/pages/hongguo.html) · [EN](https://finewisdom.top/en/pages/hongguo.html) | `hongguo_search`, `hongguo_series_detail`, `hongguo_toplist` |
| **豆瓣** (Douban) | 4 | `/mcp/douban` | [Docs](https://finewisdom.top/console/pages/douban.html) · [EN](https://finewisdom.top/en/pages/douban.html) | `douban_search`, `douban_reviews`, `douban_comments` |
| **网易云音乐** (NetEase Cloud Music) | 3 | `/mcp/netease` | [Docs](https://finewisdom.top/console/pages/netease.html) · [EN](https://finewisdom.top/en/pages/netease.html) | `netease_toplist`, `netease_playlist`, `netease_comments` |
| **TikTok** (TikTok & TikTok Shop) | 13 | `/mcp/tiktok` | [Docs](https://finewisdom.top/console/pages/tiktok.html) · [EN](https://finewisdom.top/en/pages/tiktok.html) | `tiktok_keyword_search`, `tiktok_post_comments`, `tiktok_post_detail` |
| **Instagram** (Instagram) | 7 | `/mcp/instagram` | [Docs](https://finewisdom.top/console/pages/instagram.html) · [EN](https://finewisdom.top/en/pages/instagram.html) | `ig_keyword_search`, `ig_post_comments`, `ig_post_detail` |
| **YouTube** (YouTube) | 6 | `/mcp/youtube` | [Docs](https://finewisdom.top/console/pages/youtube.html) · [EN](https://finewisdom.top/en/pages/youtube.html) | `yt_keyword_search`, `yt_post_comments`, `yt_post_detail` |
| **Twitter/X** (X (Twitter)) | 6 | `/mcp/twitter` | [Docs](https://finewisdom.top/console/pages/twitter.html) · [EN](https://finewisdom.top/en/pages/twitter.html) | `tw_keyword_search`, `tw_post_comments`, `tw_post_detail` |
| **LinkedIn** (LinkedIn) | 12 | `/mcp/linkedin` | [Docs](https://finewisdom.top/console/pages/linkedin.html) · [EN](https://finewisdom.top/en/pages/linkedin.html) | `li_job_detail`, `li_post_detail`, `li_followers` |
| **Facebook** (Facebook) | 9 | `/mcp/facebook` | [Docs](https://finewisdom.top/console/pages/facebook.html) · [EN](https://finewisdom.top/en/pages/facebook.html) | `fb_ads`, `fb_comments`, `fb_followers` |
| **淘宝** (Taobao / Tmall) | 9 | `/mcp/taobao` | [Docs](https://finewisdom.top/console/pages/taobao.html) · [EN](https://finewisdom.top/en/pages/taobao.html) | `taobao_comments`, `taobao_item_get`, `taobao_item_get_v2` |
| **京东** (JD.com) | 15 | `/mcp/jd` | [Docs](https://finewisdom.top/console/pages/jd.html) · [EN](https://finewisdom.top/en/pages/jd.html) | `jd_comments`, `jd_item_get`, `jd_item_get_v2` |
| **1688** (1688 Wholesale) | 5 | `/mcp/1688` | [Docs](https://finewisdom.top/console/pages/1688.html) · [EN](https://finewisdom.top/en/pages/1688.html) | `item_get_1688`, `item_get_company_1688`, `item_review_1688` |

### Machine-Readable Discovery (No Auth Required)

- Capability Catalogue: [`https://finewisdom.top/catalog.json`](https://finewisdom.top/catalog.json)
- OpenAPI 3.1 Spec: [`https://finewisdom.top/openapi.json`](https://finewisdom.top/openapi.json)
- MCP Server Card: [`https://finewisdom.top/.well-known/mcp/server-card.json`](https://finewisdom.top/.well-known/mcp/server-card.json)
- LLM Docs: [`llms.txt`](https://finewisdom.top/llms.txt) · [`en/llms.txt`](https://finewisdom.top/en/llms.txt) · [`llms-full.txt`](https://finewisdom.top/llms-full.txt) · [`agents.md`](https://finewisdom.top/agents.md)

---

## Complete Endpoint Reference (`*` = required param)

### 抖音 / Douyin（36 个 · MCP: `/mcp/douyin`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`douyin_author_info`](https://finewisdom.top/api-docs/douyin_author_info.html) | 获取抖音作者详细信息 | 0.1 | `sec_user_id`* |
| [`douyin_author_search`](https://finewisdom.top/api-docs/douyin_author_search.html) | 搜索抖音作者作品 | 0.2 | `sec_user_id`*, `cursor` |
| [`douyin_billboard_challenge_hot`](https://finewisdom.top/api-docs/douyin_billboard_challenge_hot.html) | 抖音热门话题挑战榜 | 0.1 | - |
| [`douyin_billboard_high_completion`](https://finewisdom.top/api-docs/douyin_billboard_high_completion.html) | 抖音高完播率视频榜 | 0.1 | `keyword`, `page_token`, `time_window` |
| [`douyin_billboard_low_fan_explosion`](https://finewisdom.top/api-docs/douyin_billboard_low_fan_explosion.html) | 抖音低粉爆款视频榜 | 0.1 | `keyword`, `page_token`, `time_window` |
| [`douyin_billboard_rise_list`](https://finewisdom.top/api-docs/douyin_billboard_rise_list.html) | 抖音上升热点榜 | 0.1 | `keyword`, `page_token` |
| [`douyin_billboard_search_hot`](https://finewisdom.top/api-docs/douyin_billboard_search_hot.html) | 抖音热门搜索榜 | 0.1 | `keyword`, `page_token`, `time_window` |
| [`douyin_billboard_topic_hot`](https://finewisdom.top/api-docs/douyin_billboard_topic_hot.html) | 抖音热门话题榜 | 0.1 | `keyword`, `page_token`, `time_window` |
| [`douyin_billboard_video_hot`](https://finewisdom.top/api-docs/douyin_billboard_video_hot.html) | 抖音热门视频榜 | 0.1 | `board`, `keyword`, `page_token`, `time_window` |
| [`douyin_danmaku`](https://finewisdom.top/api-docs/douyin_danmaku.html) | 抖音视频弹幕 | 0.1 | `url`*, `page_token`, `limit` |
| [`douyin_get_shop_id`](https://finewisdom.top/api-docs/douyin_get_shop_id.html) | 抖音商品/店铺反查数字店铺ID，输入自动识别。商品输入：分享短链（v.douyin.com/xxx）、商品页链接或商品数字ID，返回所属店铺的数字shop_id、店铺名与作者ID；店铺输入：店铺主页链接（haohuo.j | 0.1 | `input`* |
| [`douyin_keyword_search`](https://finewisdom.top/api-docs/douyin_keyword_search.html) | 按关键词搜索抖音内容（综合搜索，返回视频列表）。每页约 25 条，单次实际返回 23~24 条；page>0 时服务端自动预热首页获取 search_id 完成翻页链（预热不计费）；触发风控或无结果时返回 code:fa | 0.1 | `keyword`*, `page` |
| [`douyin_post_history`](https://finewisdom.top/api-docs/douyin_post_history.html) | 抖音视频数据历史趋势 | 0.1 | `url`*, `limit` |
| [`douyin_product_comments`](https://finewisdom.top/api-docs/douyin_product_comments.html) | 获取抖音商品评论列表 | 0.2 | `product_id`*, `page` |
| [`douyin_product_detail`](https://finewisdom.top/api-docs/douyin_product_detail.html) | 获取抖音商品详情 | 0.3 | `product_id`* |
| [`douyin_product_detail_v2`](https://finewisdom.top/api-docs/douyin_product_detail_v2.html) | 获取抖音商品详情（原生结构）。原样返回抖音结构：status_code + promotion_h5（标题/价格/店铺券/SKU 都在 promotion_h5 内，字段与抖音同名同层，不做字段转换）。与 v1、v3 是 | 0.2 | `product_id`*, `sku_id` |
| [`douyin_product_detail_v3`](https://finewisdom.top/api-docs/douyin_product_detail_v3.html) | 获取抖音商品详情（字段已归一化）。返回标题、价格、优惠价、已售数、店铺、主图/详情图、规格组、服务保障、在售状态。异步处理，通常 3-10 秒。 | 0.3 | `product_id`* |
| [`douyin_product_detail_v4`](https://finewisdom.top/api-docs/douyin_product_detail_v4.html) | 获取抖音商品详情（原生结构 + SKU 级价格库存，一次调用合并返回）。返回与 v2 相同的原生详情（status_code + promotion_h5，标题/价格区/店铺/SKU 规格表原样），另在顶层追加 sku_ | 0.3 | `product_id`*, `sku_id` |
| [`douyin_product_keyword_search`](https://finewisdom.top/api-docs/douyin_product_keyword_search.html) | 按关键词搜索抖音商城商品。单次固定返回最多 5 条，暂不支持翻页；page>0 直接返回失败且不扣费 | 0.3 | `keyword`*, `page`, `count` |
| [`douyin_product_keyword_search_v2`](https://finewisdom.top/api-docs/douyin_product_keyword_search_v2.html) | 抖音商城商品关键词搜索（备用源版）。按关键词搜索抖音电商商品，返回 data.summary_promotions（product_id/promotion_id/商品名/价格/主图/月销量/店铺信息）与 has_mor | 0.4 | `keyword`*, `page`, `search_id` |
| [`douyin_resolve_links`](https://finewisdom.top/api-docs/douyin_resolve_links.html) | 抖音链接/口令识别还原 | 0.1 | `text`*, `limit` |
| [`douyin_series_detail`](https://finewisdom.top/api-docs/douyin_series_detail.html) | 抖音短剧详情 | 0.1 | `series_id`* |
| [`douyin_series_posts`](https://finewisdom.top/api-docs/douyin_series_posts.html) | 抖音短剧分集列表 | 0.1 | `series_id`*, `page_token` |
| [`douyin_shop_products`](https://finewisdom.top/api-docs/douyin_shop_products.html) | 抖音店铺商品列表 | 0.2 | `shop_id`*, `page`, `page_token` |
| [`douyin_shop_search`](https://finewisdom.top/api-docs/douyin_shop_search.html) | 搜索抖音店铺商品 | 0.3 | `shop_id`*, `page` |
| [`douyin_shop_search_v2`](https://finewisdom.top/api-docs/douyin_shop_search_v2.html) | 抖音店铺搜索 v2（内部重试版）。与 douyin_shop_search 返回结构一致（promotion_id、product_id、title、price、cover、product_tags、month_sale | 0.3 | `shop_id`*, `page` |
| [`douyin_shop_search_v3`](https://finewisdom.top/api-docs/douyin_shop_search_v3.html) | 抖音店铺搜索 v3（备用源版）。按店铺ID分页返回商品列表（data.products：product_id/promotion_id/title/price/cover/product_tags/month_sales | 0.3 | `shop_id`*, `page` |
| [`douyin_transcript`](https://finewisdom.top/api-docs/douyin_transcript.html) | 抖音视频字幕/口播文案提取 | 0.1 | `url`* |
| [`douyin_user_search`](https://finewisdom.top/api-docs/douyin_user_search.html) | 按关键词搜索抖音用户（昵称、抖音号或相关词），返回用户列表，含 sec_uid、uid、抖音号、昵称、签名、头像、粉丝数、获赞数与认证信息。每页约 11~12 条；首页 cursor 传 0，下一页传返回的 next_c | 0.1 | `keyword`*, `cursor` |
| [`douyin_video_comments`](https://finewisdom.top/api-docs/douyin_video_comments.html) | 获取抖音视频的评论列表 | 0.2 | `aweme_id`*, `page` |
| [`douyin_video_detail`](https://finewisdom.top/api-docs/douyin_video_detail.html) | 获取抖音视频详细信息 | 0.1 | `aweme_id`* |
| [`douyin_video_like_count`](https://finewisdom.top/api-docs/douyin_video_like_count.html) | 获取抖音视频点赞数 | 0.1 | `aweme_id`* |
| [`douyin_video_play_count`](https://finewisdom.top/api-docs/douyin_video_play_count.html) | 获取抖音视频播放量 | 0.1 | `aweme_id`* |
| [`douyin_xingtu_creator_analytics`](https://finewisdom.top/api-docs/douyin_xingtu_creator_analytics.html) | 抖音星图达人数据分析 | 0.1 | `douyin_id`* |
| [`douyin_xingtu_creator_search`](https://finewisdom.top/api-docs/douyin_xingtu_creator_search.html) | 抖音星图达人搜索 | 0.1 | `keyword`* |
| [`douyin_xingtu_rate_card`](https://finewisdom.top/api-docs/douyin_xingtu_rate_card.html) | 抖音星图达人报价卡 | 0.1 | `douyin_id`* |

### 小红书 / Xiaohongshu (RedNote)（15 个 · MCP: `/mcp/xhs`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`xhs_followers_list`](https://finewisdom.top/api-docs/xhs_followers_list.html) | 小红书用户粉丝列表 | 0.1 | `user_id`*, `page_token` |
| [`xhs_note_comments`](https://finewisdom.top/api-docs/xhs_note_comments.html) | 获取小红书笔记的一级评论列表 | 0.2 | `note_id`*, `start`, `sort_strategy` |
| [`xhs_note_detail`](https://finewisdom.top/api-docs/xhs_note_detail.html) | 获取小红书笔记详细信息，包括标题、内容、图片、视频等 | 0.2 | `note_id`* |
| [`xhs_note_detail_read`](https://finewisdom.top/api-docs/xhs_note_detail_read.html) | 笔记详情（含阅读数）：小红书笔记详情 + 蒲公英投放指标（总阅读量/总曝光量/互动量/点赞/收藏/评论），按次计费0.3元 | 0.3 | `note_id`* |
| [`xhs_note_detail_v2`](https://finewisdom.top/api-docs/xhs_note_detail_v2.html) | 小红书笔记详情V2：获取笔记标题、正文、作者、发布时间及赞藏评享等互动数据，按次计费0.2元，失败不扣费。 | 0.2 | `note_id`*, `url` |
| [`xhs_note_location`](https://finewisdom.top/api-docs/xhs_note_location.html) | 小红书笔记位置信息 | 0.1 | `url`* |
| [`xhs_note_search`](https://finewisdom.top/api-docs/xhs_note_search.html) | 通过关键词搜索小红书笔记，支持排序和筛选 | 0.2 | `keyword`*, `page`, `sort_type`, `note_type`, `note_time` |
| [`xhs_note_search_v1`](https://finewisdom.top/api-docs/xhs_note_search_v1.html) | 通过关键词搜索小红书笔记（与xhs_note_search同能力、参数兼容，二选一） | 0.2 | `keyword`*, `page`, `sort_type`, `note_type`, `note_time`, `search_id`, `search_session_id` |
| [`xhs_product_detail`](https://finewisdom.top/api-docs/xhs_product_detail.html) | 小红书商品详情 | 0.1 | `product_id`* |
| [`xhs_product_reviews`](https://finewisdom.top/api-docs/xhs_product_reviews.html) | 小红书商品评论 | 0.1 | `product_id`*, `page_token`, `sort` |
| [`xhs_product_search`](https://finewisdom.top/api-docs/xhs_product_search.html) | 小红书商品搜索 | 0.1 | `keyword`*, `page_token` |
| [`xhs_sub_comments`](https://finewisdom.top/api-docs/xhs_sub_comments.html) | 获取某条评论下的二级评论列表 | 0.2 | `note_id`*, `comment_id`*, `start` |
| [`xhs_user_info`](https://finewisdom.top/api-docs/xhs_user_info.html) | 获取小红书用户信息，包括粉丝数、笔记数、获赞数等 | 0.2 | `user_id`* |
| [`xhs_user_notes`](https://finewisdom.top/api-docs/xhs_user_notes.html) | 获取用户发布的笔记列表，支持翻页 | 0.2 | `userid`*, `cursor` |
| [`xhs_user_notes_v2`](https://finewisdom.top/api-docs/xhs_user_notes_v2.html) | 小红书用户笔记列表V2（备用源版）：按用户ID获取该账号发布的笔记列表（每页约30条），支持翻页。返回 id、url（含访问令牌，可直接用于详情/评论接口）、title、like_count、posted_at、auth | 0.2 | `user_id`*, `page_token` |

### 小红书蒲公英 / Xiaohongshu Pugongying (PGY KOL)（13 个 · MCP: `/mcp/pgy`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`pgy_author_growth`](https://finewisdom.top/api-docs/pgy_author_growth.html) | 蒲公英作者成长表现：作者成长表现：粉丝量、涨粉数、成长系数、同类排名 | 0.1 | `userid`* |
| [`pgy_author_info`](https://finewisdom.top/api-docs/pgy_author_info.html) | 蒲公英作者信息：蒲公英作者详情：粉丝量、赞藏、笔记报价、人设标签 | 0.1 | `userid`* |
| [`pgy_author_notes`](https://finewisdom.top/api-docs/pgy_author_notes.html) | 蒲公英作者笔记列表：作者合作笔记列表：阅读/互动/品牌/日期，可筛选排序 | 0.1 | `userid`*, `page`, `note_type`, `order_type` |
| [`pgy_author_performance`](https://finewisdom.top/api-docs/pgy_author_performance.html) | 蒲公英作者数据表现：作者笔记数据表现：阅读中位数、互动率等聚合指标 | 0.1 | `userid`*, `business`, `note_type`, `date_type` |
| [`pgy_content_square`](https://finewisdom.top/api-docs/pgy_content_square.html) | 蒲公英内容广场笔记搜索 | 0.3 | `keyword`*, `page_token` |
| [`pgy_core_metrics`](https://finewisdom.top/api-docs/pgy_core_metrics.html) | 蒲公英核心指标：核心商业化指标：CPV/CPE/CPM 每日序列 | 0.1 | `userid`*, `business`, `note_type`, `date_type` |
| [`pgy_data_overview`](https://finewisdom.top/api-docs/pgy_data_overview.html) | 蒲公英数据概览：蒲公英作者数据概览：CPM/CPE、阅读成本等商业化指标 | 0.1 | `userid`*, `business` |
| [`pgy_fans_growth`](https://finewisdom.top/api-docs/pgy_fans_growth.html) | 蒲公英粉丝增长：作者近30/60天粉丝增长趋势与每日明细 | 0.1 | `userid`*, `date_type`, `increase_type` |
| [`pgy_fans_tags`](https://finewisdom.top/api-docs/pgy_fans_tags.html) | 蒲公英粉丝画像：作者粉丝画像：年龄/性别/地域/兴趣分布 | 0.1 | `userid`* |
| [`pgy_kol_list`](https://finewisdom.top/api-docs/pgy_kol_list.html) | 蒲公英达人列表：搜索蒲公英达人（关键词/性别/地域/人设标签/签约状态筛选），返回粉丝量级与报价 | 0.1 | `keyword`, `search_type`, `page_num`, `gender`, `location`, `personal_tags`, `signed`, `fans_gender` |
| [`pgy_note_detail`](https://finewisdom.top/api-docs/pgy_note_detail.html) | 蒲公英笔记详情：蒲公英笔记商业化详情：链接、数据、合作品牌 | 0.1 | `note_id`* |
| [`pgy_notes_batch`](https://finewisdom.top/api-docs/pgy_notes_batch.html) | 蒲公英批量笔记详情：批量笔记详情（最多100篇/次） | 2.0 | `note_ids`* |
| [`pgy_promotion_cost`](https://finewisdom.top/api-docs/pgy_promotion_cost.html) | 蒲公英推广成本估算：作者推广成本估算与投放建议价格区间 | 0.1 | `userid`* |

### 微博 / Weibo（7 个 · MCP: `/mcp/weibo`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`weibo_hot_search`](https://finewisdom.top/api-docs/weibo_hot_search.html) | 获取微博热搜榜 | 0.2 | - |
| [`weibo_keyword_search`](https://finewisdom.top/api-docs/weibo_keyword_search.html) | 按关键词搜索微博 | 0.1 | `query`*, `page` |
| [`weibo_post_comments`](https://finewisdom.top/api-docs/weibo_post_comments.html) | 获取微博帖子评论列表 | 0.2 | `post_id`*, `count`, `max_id` |
| [`weibo_post_detail`](https://finewisdom.top/api-docs/weibo_post_detail.html) | 获取微博帖子详情（含互动量） | 0.1 | `post_id`* |
| [`weibo_sub_comments`](https://finewisdom.top/api-docs/weibo_sub_comments.html) | 获取微博评论的回复列表 | 0.2 | `comment_id`* |
| [`weibo_user_info`](https://finewisdom.top/api-docs/weibo_user_info.html) | 获取微博用户信息 | 0.1 | `uid`* |
| [`weibo_user_posts`](https://finewisdom.top/api-docs/weibo_user_posts.html) | 获取微博用户帖子列表 | 0.1 | `uid`*, `page` |

### B站 / Bilibili（7 个 · MCP: `/mcp/bilibili`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`bili_hot_search`](https://finewisdom.top/api-docs/bili_hot_search.html) | 获取B站热搜词 | 0.1 | `limit` |
| [`bili_keyword_search`](https://finewisdom.top/api-docs/bili_keyword_search.html) | B站综合搜索 | 0.1 | `keyword`*, `order`, `page` |
| [`bili_post_comments`](https://finewisdom.top/api-docs/bili_post_comments.html) | 获取B站视频评论 | 0.2 | `bv_id`*, `page` |
| [`bili_post_detail`](https://finewisdom.top/api-docs/bili_post_detail.html) | 获取B站视频详情 | 0.1 | `bv_id`* |
| [`bili_sub_comments`](https://finewisdom.top/api-docs/bili_sub_comments.html) | 获取B站评论的回复 | 0.2 | `bv_id`*, `rpid`* |
| [`bili_user_info`](https://finewisdom.top/api-docs/bili_user_info.html) | 获取B站UP主信息 | 0.1 | `uid`* |
| [`bili_user_posts`](https://finewisdom.top/api-docs/bili_user_posts.html) | 获取B站UP主投稿列表 | 0.1 | `uid`*, `page` |

### 知乎 / Zhihu（7 个 · MCP: `/mcp/zhihu`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`zhihu_hot_list`](https://finewisdom.top/api-docs/zhihu_hot_list.html) | 获取知乎热榜 | 0.1 | - |
| [`zhihu_keyword_search`](https://finewisdom.top/api-docs/zhihu_keyword_search.html) | 按关键词搜索知乎文章 | 0.1 | `keyword`*, `offset`, `limit` |
| [`zhihu_post_comments`](https://finewisdom.top/api-docs/zhihu_post_comments.html) | 获取知乎回答评论列表 | 0.2 | `answer_id`*, `limit`, `offset` |
| [`zhihu_post_detail`](https://finewisdom.top/api-docs/zhihu_post_detail.html) | 获取知乎回答详情 | 0.1 | `answer_id`* |
| [`zhihu_sub_comments`](https://finewisdom.top/api-docs/zhihu_sub_comments.html) | 获取知乎评论的子评论 | 0.2 | `comment_id`* |
| [`zhihu_user_info`](https://finewisdom.top/api-docs/zhihu_user_info.html) | 获取知乎用户信息 | 0.1 | `user_url_token`* |
| [`zhihu_user_posts`](https://finewisdom.top/api-docs/zhihu_user_posts.html) | 获取知乎用户的回答列表 | 0.1 | `user_url_token`*, `offset`, `limit` |

### 快手 / Kuaishou（7 个 · MCP: `/mcp/kuaishou`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`ks_hot_list`](https://finewisdom.top/api-docs/ks_hot_list.html) | 获取快手热榜 | 0.1 | - |
| [`ks_keyword_search`](https://finewisdom.top/api-docs/ks_keyword_search.html) | 按关键词搜索快手内容 | 0.3 | `keyword`*, `cursor` |
| [`ks_post_comments`](https://finewisdom.top/api-docs/ks_post_comments.html) | 获取快手视频评论列表 | 0.2 | `photo_id`*, `cursor` |
| [`ks_post_detail`](https://finewisdom.top/api-docs/ks_post_detail.html) | 获取快手视频详情 | 0.2 | `photo_id`* |
| [`ks_sub_comments`](https://finewisdom.top/api-docs/ks_sub_comments.html) | 获取快手评论的回复 | 0.2 | `photo_id`*, `root_comment_id`* |
| [`ks_user_info`](https://finewisdom.top/api-docs/ks_user_info.html) | 获取快手用户信息 | 0.2 | `user_id`* |
| [`ks_user_posts`](https://finewisdom.top/api-docs/ks_user_posts.html) | 获取快手用户视频列表 | 0.3 | `user_id`*, `cursor` |

### 微信视频号 / WeChat Channels（7 个 · MCP: `/mcp/shipinhao`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`channels_post_comments`](https://finewisdom.top/api-docs/channels_post_comments.html) | 获取视频号作品评论 | 0.2 | `object_id`*, `comment_id`, `last_buffer` |
| [`channels_post_detail`](https://finewisdom.top/api-docs/channels_post_detail.html) | 获取微信视频号作品详情 | 0.3 | `share_url`, `object_id` |
| [`channels_search_in_channel`](https://finewisdom.top/api-docs/channels_search_in_channel.html) | 在视频号账号内搜索作品 | 0.3 | `username`*, `keyword`* |
| [`channels_search_videos`](https://finewisdom.top/api-docs/channels_search_videos.html) | 搜索视频号视频（关键词，非号内搜索；支持排序/发布时间/时长筛选） | 0.2 | `keyword`*, `sort`, `publish_time`, `duration`, `cursor`, `offset`, `raw` |
| [`channels_sub_comments`](https://finewisdom.top/api-docs/channels_sub_comments.html) | 获取视频号评论的回复 | 0.2 | `object_id`*, `comment_id`* |
| [`channels_user_info`](https://finewisdom.top/api-docs/channels_user_info.html) | 获取视频号账号资料 | 0.3 | `username`* |
| [`channels_user_posts`](https://finewisdom.top/api-docs/channels_user_posts.html) | 获取视频号账号作品列表 | 0.3 | `username`*, `last_buffer` |

### 微信公众号 / WeChat Official Accounts（5 个 · MCP: `/mcp/wechat_mp`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`wechat_mp_account_articles`](https://finewisdom.top/api-docs/wechat_mp_account_articles.html) | 获取公众号历史发文列表（文章 tab，offset 游标翻页） | 0.2 | `username`*, `offset`, `item_show_type`, `page_size`, `raw` |
| [`wechat_mp_account_profile`](https://finewisdom.top/api-docs/wechat_mp_account_profile.html) | 获取公众号资料（昵称/IP 属地/原创文章数/关联视频号） | 0.2 | `username`*, `raw` |
| [`wechat_mp_article_comments`](https://finewisdom.top/api-docs/wechat_mp_article_comments.html) | 获取公众号文章评论（一级评论单页，buffer 游标翻页） | 0.2 | `url`*, `buffer`, `comment_id`, `raw` |
| [`wechat_mp_article_detail`](https://finewisdom.top/api-docs/wechat_mp_article_detail.html) | 获取公众号文章详情（H5 版：正文/标题/作者/封面/发布时间/合集） | 0.2 | `url`*, `raw`, `h5` |
| [`wechat_mp_article_stats`](https://finewisdom.top/api-docs/wechat_mp_article_stats.html) | 获取公众号文章互动数据（阅读量/点赞/在看/分享/收藏/评论数/星标） | 0.2 | `url`*, `h5`, `raw` |

### 今日头条 / Toutiao（7 个 · MCP: `/mcp/toutiao`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`toutiao_article_detail`](https://finewisdom.top/api-docs/toutiao_article_detail.html) | 今日头条文章详情：按文章链接或文章ID获取标题、正文、作者、阅读量、点赞数、评论数、分享数、发布时间等。 | 0.2 | `url`* |
| [`toutiao_comment_replies`](https://finewisdom.top/api-docs/toutiao_comment_replies.html) | 今日头条评论回复：按一级评论ID获取回复列表（内容、点赞数、回复者信息等），每页约20条，翻页传 next_page_token。 | 0.3 | `comment_id`*, `page_token` |
| [`toutiao_comments`](https://finewisdom.top/api-docs/toutiao_comments.html) | 今日头条评论列表：按文章或视频链接/ID获取评论（内容、点赞数、回复数、评论者信息、IP属地等），每页约20条，翻页传 next_page_token。 | 0.2 | `url`*, `page_token` |
| [`toutiao_hot`](https://finewisdom.top/api-docs/toutiao_hot.html) | 今日头条热榜：获取今日头条实时热榜（标题、热度值、原文链接、分类、缩略图等）。 | 0.2 | `limit` |
| [`toutiao_user_info`](https://finewisdom.top/api-docs/toutiao_user_info.html) | 今日头条用户信息：按用户主页链接或主页ID获取昵称、头像、简介、粉丝数、获赞数、认证信息等。 | 0.2 | `user_id`* |
| [`toutiao_user_posts`](https://finewisdom.top/api-docs/toutiao_user_posts.html) | 今日头条用户内容：按用户主页链接或主页ID获取该用户发布的内容列表（文章/视频/动态），支持 tab 筛选，每页约20条。 | 0.2 | `user_id`*, `tab`, `page_token` |
| [`toutiao_video_detail`](https://finewisdom.top/api-docs/toutiao_video_detail.html) | 今日头条视频详情：按视频链接或视频ID获取标题、时长、播放量、点赞数、评论数、分享数、收藏数、视频地址等。 | 0.2 | `url`* |

### 红果短剧 / Hongguo Short Drama（4 个 · MCP: `/mcp/hongguo`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`hongguo_search`](https://finewisdom.top/api-docs/hongguo_search.html) | 红果短剧搜索（keyword 短剧名，exact=true 精确匹配） | 0.3 | `keyword`*, `exact`, `page_token` |
| [`hongguo_search_suggest`](https://finewisdom.top/api-docs/hongguo_search_suggest.html) | 红果短剧搜索联想词（keyword 关键词） | 0.1 | `keyword`*, `limit` |
| [`hongguo_series_detail`](https://finewisdom.top/api-docs/hongguo_series_detail.html) | 红果短剧详情（url=短剧链接） | 0.1 | `url`* |
| [`hongguo_toplist`](https://finewisdom.top/api-docs/hongguo_toplist.html) | 红果短剧榜单（board 七选一：hot=热播榜，followed=追更榜，prestige=臻果榜，subscribe=预约榜，new=新剧榜，hot_search=热搜榜，must_watch=必看榜；categor | 0.2 | `board`*, `category`, `exact`, `page_token` |

### 豆瓣 / Douban（4 个 · MCP: `/mcp/douban`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`douban_comments`](https://finewisdom.top/api-docs/douban_comments.html) | 豆瓣短评 | 0.1 | `url`*, `page_token` |
| [`douban_group_topic`](https://finewisdom.top/api-docs/douban_group_topic.html) | 豆瓣小组话题及回复 | 0.1 | `url`*, `max_replies`, `page_token` |
| [`douban_reviews`](https://finewisdom.top/api-docs/douban_reviews.html) | 豆瓣长评 | 0.4 | `url`* |
| [`douban_search`](https://finewisdom.top/api-docs/douban_search.html) | 豆瓣搜索 | 0.1 | `keyword`*, `page_token`, `search_type`, `type` |

### 网易云音乐 / NetEase Cloud Music（3 个 · MCP: `/mcp/netease`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`netease_comments`](https://finewisdom.top/api-docs/netease_comments.html) | 网易云音乐歌曲评论 | 0.1 | `song_id`*, `page_token`, `sort` |
| [`netease_playlist`](https://finewisdom.top/api-docs/netease_playlist.html) | 网易云音乐歌单歌曲列表 | 0.1 | `playlist_id`*, `page_token` |
| [`netease_toplist`](https://finewisdom.top/api-docs/netease_toplist.html) | 网易云音乐榜单 | 0.1 | `page_token` |

### TikTok / TikTok & TikTok Shop（13 个 · MCP: `/mcp/tiktok`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`tiktok_keyword_search`](https://finewisdom.top/api-docs/tiktok_keyword_search.html) | TikTok综合搜索 | 0.1 | `keyword`* |
| [`tiktok_post_comments`](https://finewisdom.top/api-docs/tiktok_post_comments.html) | 获取TikTok视频评论 | 0.1 | `item_id`*, `cursor`, `count` |
| [`tiktok_post_detail`](https://finewisdom.top/api-docs/tiktok_post_detail.html) | 获取TikTok视频详情 | 0.1 | `item_id`* |
| [`tiktok_shop_categories`](https://finewisdom.top/api-docs/tiktok_shop_categories.html) | 获取TikTok商城类目 | 0.2 | `region` |
| [`tiktok_shop_category_products`](https://finewisdom.top/api-docs/tiktok_shop_category_products.html) | 获取TikTok类目商品 | 0.2 | `category_id`*, `offset`, `region` |
| [`tiktok_shop_hot_products`](https://finewisdom.top/api-docs/tiktok_shop_hot_products.html) | 获取TikTok商城热卖榜 | 0.2 | `region`, `count`, `exclude_product_ids` |
| [`tiktok_shop_product_detail`](https://finewisdom.top/api-docs/tiktok_shop_product_detail.html) | 获取TikTok商品详情 | 0.2 | `product_id`*, `region` |
| [`tiktok_shop_product_reviews`](https://finewisdom.top/api-docs/tiktok_shop_product_reviews.html) | 获取TikTok商品评论 | 0.2 | `product_id`*, `page_start`, `region` |
| [`tiktok_shop_product_search`](https://finewisdom.top/api-docs/tiktok_shop_product_search.html) | 搜索TikTok商城商品 | 0.2 | `search_word`*, `offset`, `page_token`, `region` |
| [`tiktok_shop_seller_products`](https://finewisdom.top/api-docs/tiktok_shop_seller_products.html) | 获取TikTok店铺商品 | 0.2 | `seller_id`*, `search_params`, `region` |
| [`tiktok_sub_comments`](https://finewisdom.top/api-docs/tiktok_sub_comments.html) | 获取TikTok评论回复 | 0.1 | `item_id`*, `comment_id`* |
| [`tiktok_user_info`](https://finewisdom.top/api-docs/tiktok_user_info.html) | 获取TikTok用户信息 | 0.1 | `unique_id`, `sec_uid` |
| [`tiktok_user_posts`](https://finewisdom.top/api-docs/tiktok_user_posts.html) | 获取TikTok用户视频列表 | 0.1 | `sec_uid`* |

### Instagram / Instagram（7 个 · MCP: `/mcp/instagram`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`ig_keyword_search`](https://finewisdom.top/api-docs/ig_keyword_search.html) | Instagram综合搜索（用户/话题/地点） | 0.3 | `query`* |
| [`ig_post_comments`](https://finewisdom.top/api-docs/ig_post_comments.html) | 获取Instagram帖子评论（按帖子短码调用） | 0.1 | `code`*, `min_id` |
| [`ig_post_detail`](https://finewisdom.top/api-docs/ig_post_detail.html) | 按shortcode获取Instagram帖子详情 | 0.3 | `code`* |
| [`ig_shortcode_to_media_id`](https://finewisdom.top/api-docs/ig_shortcode_to_media_id.html) | 帖子shortcode转media_id（评论接口前置） | 0.2 | `shortcode`* |
| [`ig_sub_comments`](https://finewisdom.top/api-docs/ig_sub_comments.html) | 获取Instagram评论的子评论 | 0.3 | `media_id`*, `comment_id`* |
| [`ig_user_info`](https://finewisdom.top/api-docs/ig_user_info.html) | 获取Instagram用户信息 | 0.3 | `username`* |
| [`ig_user_posts`](https://finewisdom.top/api-docs/ig_user_posts.html) | 获取Instagram用户帖子列表 | 0.3 | `username`* |

### YouTube / YouTube（6 个 · MCP: `/mcp/youtube`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`yt_keyword_search`](https://finewisdom.top/api-docs/yt_keyword_search.html) | 搜索YouTube视频 | 0.1 | `keyword`*, `order_by` |
| [`yt_post_comments`](https://finewisdom.top/api-docs/yt_post_comments.html) | 获取YouTube视频评论（返回continuation_token翻页） | 0.1 | `video_id`* |
| [`yt_post_detail`](https://finewisdom.top/api-docs/yt_post_detail.html) | 获取YouTube视频详情 | 0.1 | `video_id`* |
| [`yt_sub_comments`](https://finewisdom.top/api-docs/yt_sub_comments.html) | YouTube评论翻页与回复 | 0.1 | `continuation_token`* |
| [`yt_user_info`](https://finewisdom.top/api-docs/yt_user_info.html) | 获取YouTube频道信息 | 0.1 | `channel_id`* |
| [`yt_user_posts`](https://finewisdom.top/api-docs/yt_user_posts.html) | 获取YouTube频道视频列表 | 0.1 | `channel_id`* |

### Twitter/X / X (Twitter)（6 个 · MCP: `/mcp/twitter`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`tw_keyword_search`](https://finewisdom.top/api-docs/tw_keyword_search.html) | 搜索推文 | 0.1 | `keyword`*, `search_type` |
| [`tw_post_comments`](https://finewisdom.top/api-docs/tw_post_comments.html) | 获取推文评论（回复） | 0.1 | `tweet_id`*, `cursor` |
| [`tw_post_detail`](https://finewisdom.top/api-docs/tw_post_detail.html) | 获取推文详情 | 0.1 | `tweet_id`* |
| [`tw_trending`](https://finewisdom.top/api-docs/tw_trending.html) | 获取推特趋势话题 | 0.1 | - |
| [`tw_user_info`](https://finewisdom.top/api-docs/tw_user_info.html) | 获取推特用户信息 | 0.1 | `screen_name`, `rest_id` |
| [`tw_user_posts`](https://finewisdom.top/api-docs/tw_user_posts.html) | 获取用户推文列表（screen_name 与 rest_id 二选一） | 0.1 | `screen_name`, `rest_id`, `cursor` |

### LinkedIn / LinkedIn（12 个 · MCP: `/mcp/linkedin`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`li_company_posts`](https://finewisdom.top/api-docs/li_company_posts.html) | 领英公司帖子 | 0.1 | `company`* |
| [`li_company_profile`](https://finewisdom.top/api-docs/li_company_profile.html) | 领英公司主页 | 0.1 | `company`* |
| [`li_employees`](https://finewisdom.top/api-docs/li_employees.html) | 领英公司员工列表 | 0.1 | `company`* |
| [`li_followers`](https://finewisdom.top/api-docs/li_followers.html) | 领英用户粉丝信息 | 0.1 | `username`*, `channel` |
| [`li_job_detail`](https://finewisdom.top/api-docs/li_job_detail.html) | 领英职位详情 | 0.1 | `url`* |
| [`li_jobs`](https://finewisdom.top/api-docs/li_jobs.html) | 领英职位搜索 | 0.1 | `keyword`*, `location`, `page_token` |
| [`li_person_posts`](https://finewisdom.top/api-docs/li_person_posts.html) | 领英个人帖子 | 0.1 | `username`* |
| [`li_person_profile`](https://finewisdom.top/api-docs/li_person_profile.html) | 领英个人资料（含工作经历 experience/教育经历 education） | 0.1 | `username`* |
| [`li_post_comments`](https://finewisdom.top/api-docs/li_post_comments.html) | 领英帖子评论 | 0.1 | `url`*, `num_comments` |
| [`li_post_detail`](https://finewisdom.top/api-docs/li_post_detail.html) | 领英帖子详情 | 0.1 | `url`* |
| [`li_profile_search`](https://finewisdom.top/api-docs/li_profile_search.html) | 领英个人搜索 | 0.1 | `keyword`*, `location` |
| [`li_search`](https://finewisdom.top/api-docs/li_search.html) | 领英关键词搜索 | 0.2 | `keyword`*, `date_range`, `sort` |

### Facebook / Facebook（9 个 · MCP: `/mcp/facebook`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`fb_ads`](https://finewisdom.top/api-docs/fb_ads.html) | Facebook 广告库搜索 | 0.2 | `keyword`*, `country`, `status` |
| [`fb_comments`](https://finewisdom.top/api-docs/fb_comments.html) | Facebook 帖子评论 | 0.1 | `url`* |
| [`fb_followers`](https://finewisdom.top/api-docs/fb_followers.html) | Facebook 主页粉丝 | 0.1 | `username`* |
| [`fb_marketplace`](https://finewisdom.top/api-docs/fb_marketplace.html) | Facebook Marketplace 搜索 | 0.1 | `keyword`*, `location` |
| [`fb_post`](https://finewisdom.top/api-docs/fb_post.html) | Facebook 帖子详情 | 0.1 | `url`* |
| [`fb_profile`](https://finewisdom.top/api-docs/fb_profile.html) | Facebook 主页详情 | 0.1 | `url`* |
| [`fb_reviews`](https://finewisdom.top/api-docs/fb_reviews.html) | Facebook 商家评论 | 0.1 | `url`* |
| [`fb_search`](https://finewisdom.top/api-docs/fb_search.html) | Facebook 关键词搜索 | 0.3 | `keyword`*, `content_type` |
| [`fb_user_posts`](https://finewisdom.top/api-docs/fb_user_posts.html) | Facebook 用户主页帖子 | 0.1 | `url`* |

### 淘宝 / Taobao / Tmall（9 个 · MCP: `/mcp/taobao`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`taobao_comments`](https://finewisdom.top/api-docs/taobao_comments.html) | 获取淘宝商品评论列表 | 0.2 | `item_id`*, `page` |
| [`taobao_item_get`](https://finewisdom.top/api-docs/taobao_item_get.html) | 获取淘宝商品详情信息 | 0.1 | `item_id`* |
| [`taobao_item_get_v2`](https://finewisdom.top/api-docs/taobao_item_get_v2.html) | 淘宝商品详情（备用源版）。返回 原始结构（itemId/title/price/skus/props/attribute/item_imgs/desc）；不支持的商品返回 code 202。 | 0.4 | `item_id`* |
| [`taobao_original_detail`](https://finewisdom.top/api-docs/taobao_original_detail.html) | 获取淘宝券前详情（不含券后价、券面额、佣金等，建议只用来获取标题图片等信息） | 0.1 | `item_id`* |
| [`taobao_product_detail`](https://finewisdom.top/api-docs/taobao_product_detail.html) | 淘宝商品详情：返回标题/价格/主图/SKU/库存/店铺/描述图等完整字段，含 price_usd/price_basis/seven_day_return/props_images/spec_values 等 | 0.1 | `item_id`*, `url` |
| [`taobao_questions`](https://finewisdom.top/api-docs/taobao_questions.html) | 淘宝商品问答 | 0.2 | `url`*, `page`, `page_token` |
| [`taobao_search`](https://finewisdom.top/api-docs/taobao_search.html) | 淘宝/天猫商品关键词搜索（备用源版）。按关键词搜索淘宝天猫商品，支持综合/销量/价格排序、仅天猫、价格区间筛选。返回 data.model.itemList（itemId、itemName、picUrlFull、pric | 0.4 | `keyword`*, `page`, `sort`, `tmall`, `start_price`, `end_price` |
| [`taobao_shop_search`](https://finewisdom.top/api-docs/taobao_shop_search.html) | 搜索淘宝店铺商品列表（page 1~35 约 60 条/页，支持店铺名/店铺链接/卖家ID） | 0.1 | `seller_id`, `page`, `shop_id`, `shop_name` |
| [`taobao_shop_search_v2`](https://finewisdom.top/api-docs/taobao_shop_search_v2.html) | 淘宝店铺商品列表（备用源版）。返回 data.list（itemId/title/picUrl/biz30Sold/tags/categoryId）与 pageNo/pageSize/total/hasNextPage。 | 0.4 | `seller_id`*, `shop_id`, `page` |

### 京东 / JD.com（15 个 · MCP: `/mcp/jd`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`jd_comments`](https://finewisdom.top/api-docs/jd_comments.html) | 获取京东商品评论列表 | 0.3 | `item_id`*, `page` |
| [`jd_comments_raw`](https://finewisdom.top/api-docs/jd_comments_raw.html) | 京东商品评论·原始字段版：评论列表含追评/点赞/PLUS/规格等全字段，附总页数与好评率汇总（page_info） | 0.3 | `item_id`*, `page` |
| [`jd_comments_v2`](https://finewisdom.top/api-docs/jd_comments_v2.html) | 获取京东商品评论（每页 10 条，page 语义，比 jd_comments 便宜） | 0.2 | `item_id`*, `page` |
| [`jd_description_images`](https://finewisdom.top/api-docs/jd_description_images.html) | 京东商品详情图 | 0.2 | `item_id`*, `limit` |
| [`jd_item_get`](https://finewisdom.top/api-docs/jd_item_get.html) | 获取京东商品详情信息（不含券后价、券面额、佣金等，建议只用来获取标题图片等信息） | 0.1 | `item_id`* |
| [`jd_item_get_v2`](https://finewisdom.top/api-docs/jd_item_get_v2.html) | 京东商品详情（备用源版）。返回 原始结构（itemOnly/itemInfo/priceInfo/img_list/description/shop_infos）。 | 0.4 | `item_id`* |
| [`jd_product_price`](https://finewisdom.top/api-docs/jd_product_price.html) | 京东商品价格 | 0.1 | `item_id`* |
| [`jd_question_answers`](https://finewisdom.top/api-docs/jd_question_answers.html) | 京东商品问答的回答列表 | 0.1 | `item_id`*, `question_id`*, `limit` |
| [`jd_questions`](https://finewisdom.top/api-docs/jd_questions.html) | 京东商品问答列表 | 0.1 | `item_id`*, `page_token` |
| [`jd_search`](https://finewisdom.top/api-docs/jd_search.html) | 京东商品关键词搜索 | 0.1 | `keyword`*, `page`, `page_token` |
| [`jd_search_v2`](https://finewisdom.top/api-docs/jd_search_v2.html) | 京东商品关键词搜索（备用源版）。按关键词搜索京东商品，支持类目、排序、价格区间与品牌筛选，结果含广告位（adStatus=1）。返回 data.code / curPage / hasNextPage / wareCou | 0.4 | `keyword`*, `page`, `sort`, `cid`, `cid_level`, `price_interval`, `brand` |
| [`jd_shop_info`](https://finewisdom.top/api-docs/jd_shop_info.html) | 京东店铺信息 | 0.1 | `shop_id`* |
| [`jd_shop_search`](https://finewisdom.top/api-docs/jd_shop_search.html) | 搜索京东店铺商品列表 | 0.2 | `seller_id`, `page`, `shop_id` |
| [`jd_shop_search_v2`](https://finewisdom.top/api-docs/jd_shop_search_v2.html) | 京东店铺商品列表（备用源版）。返回 data.ItemList（itemId/title/link）与 totalResults/TotalPage。 | 0.3 | `shop_id`*, `page` |
| [`jd_skus`](https://finewisdom.top/api-docs/jd_skus.html) | 京东商品全部SKU及价格 | 0.1 | `item_id`* |

### 1688 / 1688 Wholesale（5 个 · MCP: `/mcp/1688`）

| Method | Description | Price (CNY) | Params |
|---|---|---|---|
| [`item_get_1688`](https://finewisdom.top/api-docs/item_get_1688.html) | 获取1688商品详情 | 0.1 | `item_id`* |
| [`item_get_company_1688`](https://finewisdom.top/api-docs/item_get_company_1688.html) | 获取1688商家信息 | 0.1 | `seller_id`* |
| [`item_review_1688`](https://finewisdom.top/api-docs/item_review_1688.html) | 获取1688商品评论 | 0.1 | `item_id`*, `seller_nick`*, `page` |
| [`item_search_1688`](https://finewisdom.top/api-docs/item_search_1688.html) | 按关键词搜索1688商品 | 0.1 | `keyword`*, `page` |
| [`item_search_img_1688`](https://finewisdom.top/api-docs/item_search_img_1688.html) | 通过图片搜索1688商品 | 0.1 | `image_url`* |

---

## Pricing, Rate Limits & Support

- **Pricing**: ¥0.1–0.3 CNY per successful call (~$0.014–$0.042 USD). Failed/empty calls are never billed. [Cost Calculator & Comparison →](https://finewisdom.top/pricing/)
- **Rate Limit**: ~60 requests/minute/IP (~1 req/sec).
- **Status**: Daily automated health checks at [finewisdom.top/status/](https://finewisdom.top/status/).
- **Contact**: [support@finewisdom.top](mailto:support@finewisdom.top) · WeChat: `zhiwei_freelancer` · [Console](https://finewisdom.top/console/)

*Compliance notice: Public data research and analytics only. Respect target platform terms of service and applicable laws.*

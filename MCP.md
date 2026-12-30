# Finewisdom Remote MCP Server (v3.0 — Progressive Discovery)

Connect Claude Code, Claude Desktop, Cursor, Cline, Cherry Studio, Coze, or any MCP-compatible AI agent to **204 social media & e-commerce data endpoints across 22 platforms** — with zero local installation.

> **Official MCP Registry**: `io.github.yy05idiot/finewisdom` · **Server Card**: `https://finewisdom.top/.well-known/mcp/server-card.json`

## Why Progressive Discovery?

Dumping 200+ tool schemas into `tools/list` consumes ~100,000 tokens of context and degrades model tool selection. Finewisdom v3.0 solves this with **3 connection modes**:

| Mode | URL | Tools Returned | Context Size | Best For |
|---|---|---:|---:|---|
| **Progressive (Default)** | `https://finewisdom.top/mcp` | 3 (`search_apis`, `get_api_schema`, `call_api`) | **~3.1 KB** | General AI agents across all 22 platforms |
| **Platform-Scoped** | `https://finewisdom.top/mcp/<platform>` | 4–37 (`search_apis` + platform tools) | 5–35 KB | Focused agents (e.g. `/mcp/xhs`, `/mcp/douyin`, `/mcp/pgy`, `/mcp/ecommerce`, `/mcp/overseas`) |
| **Full Catalog** | `https://finewisdom.top/mcp/all` (or `/mcp?mode=all`) | 204 | ~210 KB | Clients that require direct static tool listing |

> **100% Backward Compatible**: Even on the default progressive `/mcp` endpoint, calling any legacy method name directly via `tools/call` continues to work seamlessly.

## Quick Setup

### Claude Code
```bash
claude mcp add --transport http finewisdom https://finewisdom.top/mcp --header "X-FW-Token: fw_your_token"
```

### Cursor / Claude Desktop / Cline / VS Code (`mcp.json`)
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

### Scoped Platform Examples
- Xiaohongshu (RedNote): `https://finewisdom.top/mcp/xhs`
- Xiaohongshu Pugongying (PGY KOL): `https://finewisdom.top/mcp/pgy`
- Douyin: `https://finewisdom.top/mcp/douyin`
- E-Commerce bundle (Taobao + JD + 1688 + Douyin + TikTok): `https://finewisdom.top/mcp/ecommerce`
- WeChat bundle (Channels + Official Accounts): `https://finewisdom.top/mcp/wechat`
- Global bundle (TikTok + Instagram + YouTube + X + LinkedIn + Facebook): `https://finewisdom.top/mcp/overseas`

## 3-Step Progressive Agent Workflow

1. **`search_apis(query="xiaohongshu comments", platform="xhs")`** *(Free, no token required)* — Returns matching method names, prices, and required params.
2. **`get_api_schema(methods=["xhs_note_comments"])`** *(Free, no token required)* — Returns full JSON input schema & doc link.
3. **`call_api(method="xhs_note_comments", params={"note_id": "..."})`** — Executes the live API call via `X-FW-Token`. Billed ¥0.1–0.3 CNY **only on `status=success`**; failed/empty calls are auto-refunded.

## Get a Free Token

1. Sign up at [finewisdom.top/console/](https://finewisdom.top/console/) (20 free calls included).
2. Copy your `fw_...` token into the `X-FW-Token` header (or pass `_token` inside arguments for clients that don't support custom headers).

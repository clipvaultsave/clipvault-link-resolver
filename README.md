# clipvault-link-resolver

**A free, open-source CLI by [ClipVault](https://clipvaultsave.com)** — resolve public video links from **38 platforms** into direct media URLs + metadata, powered by the **[ClipVault API](https://clipvaultsave.com/api)**.

Paste a TikTok / Douyin / YouTube / Instagram / X / Bilibili / Xiaohongshu / short-drama link (or the whole messy share text) and get back direct media URLs, title, cover, author, episodes and subtitles where available.

> Need this without code? The free web tool is at **[clipvaultsave.com](https://clipvaultsave.com)** — paste a link, save your clip, no signup, no app.

## Quick start

```bash
pip install git+https://github.com/clipvaultsave/clipvault-link-resolver
export CLIPVAULT_API_KEY=your_free_key   # free key: https://clipvaultsave.com/api

clipvault-resolve "https://www.tiktok.com/@user/video/123456"
clipvault-resolve --file links.txt --format csv -o out.csv
```

No dependencies — Python 3.8+ standard library only. Prefer no install? `git clone` the repo and run `python3 -m clipvault_link_resolver.cli ...` instead.

Try the offline part first, no key needed:

```bash
$ clipvault-resolve --extract-only "看看 https://v.douyin.com/abc/ 好"
https://v.douyin.com/abc/
```

## Free tier

The ClipVault API free tier is **50 calls/day, no card**, and **only successful parses are charged**. Get a key at [clipvaultsave.com/api](https://clipvaultsave.com/api). Paid tiers: $9 = 10,000 credits, $29 = 50,000.

## What it does

- Extracts URLs from share text locally (`--extract-only`, works offline, no key needed)
- Batch-resolves a file of links to JSON or CSV
- One API for 38 platforms, including Chinese platforms and short-drama apps (Hongguo, DramaBox, ReelShort…) that most resolvers don't cover
- Returns direct platform-CDN URLs — your machine downloads directly, nothing is proxied

## Also from ClipVault

- Web tool (free, no signup): https://clipvaultsave.com
- Developer API: https://clipvaultsave.com/api
- MCP server for AI agents: https://clipvaultsave.com/mcp
- Chrome extension, Telegram bot, subtitle `.srt` saving, whole-series short-drama archiving

## Limits & honesty

Public links only. Private, login-walled, VIP or DRM content is not supported and never will be. Use it for content you own or have the right to save.

## License

MIT. Built and maintained by ClipVault (clipvaultsave.com).

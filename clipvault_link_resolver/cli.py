#!/usr/bin/env python3
"""clipvault-link-resolver — free open-source CLI by ClipVault.

Paste a public video link (or whole share text) from TikTok, Douyin,
YouTube, Instagram, X, Bilibili, Xiaohongshu, short-drama apps and
30+ more platforms; get direct media URLs + metadata back as JSON/CSV.

Powered by the ClipVault API: https://clipvaultsave.com/api
Free tier: 50 calls/day, no card. Only successful parses are charged.

Usage:
  export CLIPVAULT_API_KEY=your_free_key   # get one at clipvaultsave.com/api
  clipvault-resolve "https://www.tiktok.com/@user/video/123"
  clipvault-resolve --file links.txt --format csv -o out.csv
  clipvault-resolve --extract-only "share text with a link inside"
"""
import argparse, csv, json, os, re, sys, urllib.request, urllib.error

API_URL = "https://clipvaultsave.com/api/v1/parse"
URL_RE = re.compile(r"https?://[^\s\"'<>，。；、）】]+", re.I)

def extract_urls(text):
    """Pull URLs out of messy share text (works offline, no API key)."""
    seen, out = set(), []
    for u in URL_RE.findall(text or ""):
        u = u.rstrip(".,;:!?")
        if u not in seen:
            seen.add(u); out.append(u)
    return out

def resolve(url, api_key, timeout=60):
    req = urllib.request.Request(
        API_URL,
        data=json.dumps({"url": url}).encode(),
        headers={"Content-Type": "application/json",
                 "Authorization": f"Bearer {api_key}",
                 "User-Agent": "clipvault-link-resolver/1.0 (+https://clipvaultsave.com)"},
        method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try: return {"error": e.code, **json.loads(e.read().decode())}
        except Exception: return {"error": e.code, "message": e.reason}

def main(argv=None):
    p = argparse.ArgumentParser(prog="clipvault-resolve",
        description="Resolve public video links via the ClipVault API (clipvaultsave.com/api)")
    p.add_argument("inputs", nargs="*", help="links or share text")
    p.add_argument("--file", help="text file, one link/share-text per line")
    p.add_argument("--format", choices=["json", "csv"], default="json")
    p.add_argument("-o", "--output", help="write to file instead of stdout")
    p.add_argument("--extract-only", action="store_true",
                   help="only extract URLs from share text (offline, free)")
    a = p.parse_args(argv)

    texts = list(a.inputs)
    if a.file:
        texts += [l.strip() for l in open(a.file, encoding="utf-8") if l.strip()]
    if not texts:
        p.print_help(); return 2
    urls = [u for t in texts for u in (extract_urls(t) or [t])]

    if a.extract_only:
        print("\n".join(urls)); return 0

    key = os.environ.get("CLIPVAULT_API_KEY", "")
    if not key:
        print("No CLIPVAULT_API_KEY set. Get a free key (50 calls/day, no card):\n"
              "  https://clipvaultsave.com/api", file=sys.stderr); return 2

    results = [{"input": u, "result": resolve(u, key)} for u in urls]
    out = open(a.output, "w", encoding="utf-8", newline="") if a.output else sys.stdout
    if a.format == "json":
        json.dump(results, out, ensure_ascii=False, indent=2); out.write("\n")
    else:
        w = csv.writer(out); w.writerow(["input", "ok", "title", "direct_url"])
        for r in results:
            d = r["result"] if isinstance(r["result"], dict) else {}
            w.writerow([r["input"], "error" not in d,
                        d.get("title", ""), d.get("direct_url") or d.get("url", "")])
    if a.output: out.close()
    return 0

if __name__ == "__main__":
    sys.exit(main())

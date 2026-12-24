"""
Project Golden Star — Zero-Click 5th-Platform Website Auto-Publisher (bharatlenshq.com)
- Appends 2 deep-dive articles per loop (10 articles/day across 5 loops under Article 28 & 29)
- Automatically updates BharatLens-Web/data/articles.json + regenerates sitemap.xml + pushes to GitHub (live on Cloudflare CDN in ~30s!)
- Usage:
    python scripts/website_publish_helper.py --articles-json "path/to/new_2_articles.json"
"""
import argparse
import json
import os
import subprocess
from datetime import datetime

WEB_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\BharatLens-Web"
ARTICLES_PATH = os.path.join(WEB_DIR, "data", "articles.json")
SITEMAP_PATH = os.path.join(WEB_DIR, "sitemap.xml")


def rebuild_sitemap(articles: list):
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
        '  <url><loc>https://bharatlenshq.com/</loc><priority>1.0</priority><changefreq>daily</changefreq></url>',
    ]
    for a in articles:
        lines.append(f'  <url><loc>https://bharatlenshq.com/#article/{a["id"]}</loc><priority>0.9</priority></url>')
    lines.append('</urlset>')
    with open(SITEMAP_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main():
    p = argparse.ArgumentParser(description="Bharat Lens Zero-Click Website Article Publisher")
    p.add_argument("--articles-json", required=True, help="JSON file containing a list of 1-2 new article objects")
    p.add_argument("--no-push", action="store_true", help="Update locally without git push")
    args = p.parse_args()

    with open(ARTICLES_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    with open(args.articles_json, "r", encoding="utf-8") as f:
        incoming = json.load(f)
    if isinstance(incoming, dict):
        incoming = [incoming]

    existing_ids = {a["id"] for a in data["articles"]}
    added = []
    for art in reversed(incoming):
        if art["id"] in existing_ids:
            data["articles"] = [art if a["id"] == art["id"] else a for a in data["articles"]]
        else:
            for a in data["articles"]:
                a["featured"] = False
            art["featured"] = True
            data["articles"].insert(0, art)
        added.append(art["id"])

    data["site"]["lastUpdated"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%S+05:30")
    with open(ARTICLES_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    rebuild_sitemap(data["articles"])

    if not args.no_push:
        subprocess.run(["git", "add", "data/articles.json", "sitemap.xml"], cwd=WEB_DIR, check=True)
        subprocess.run(["git", "commit", "-m", f"Auto-publish {len(added)} article(s): {', '.join(added)}"], cwd=WEB_DIR, check=True)
        subprocess.run(["git", "push", "origin", "main"], cwd=WEB_DIR, check=True)

    print(json.dumps({
        "status": "WEBSITE_PUBLISHED",
        "added_ids": added,
        "total_articles": len(data["articles"]),
        "live_urls": [f"https://bharatlenshq.com/#article/{i}" for i in added],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

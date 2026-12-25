"""
Project Golden Star — Zero-Click 5th-Platform Website & HQ Store Auto-Publisher (bharatlenshq.com)
- Enforces Article 28 & 29 (Updated 25 Dec 2026):
  2 Deep-Dive Articles + 1 BharatLens HQ Store Product per loop (10 Articles + 5 Products/day across 5 loops!)
- Automatically updates BharatLens-Web/data/articles.json and/or data/store_catalog.json,
  regenerates complete sitemap.xml (including all Razorpay KYC policy pages + articles),
  and pushes to GitHub (live on Cloudflare CDN in ~30s!).
- Usage:
    python scripts/website_publish_helper.py --articles-json "new_2_articles.json" [--product-json "new_product.json"]
"""
import argparse
import json
import os
import subprocess
from datetime import datetime

WEB_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\BharatLens-Web"
ARTICLES_PATH = os.path.join(WEB_DIR, "data", "articles.json")
STORE_PATH = os.path.join(WEB_DIR, "data", "store_catalog.json")
SITEMAP_PATH = os.path.join(WEB_DIR, "sitemap.xml")


def rebuild_sitemap(articles: list):
    today = datetime.now().strftime("%Y-%m-%d")
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
        f'  <url><loc>https://bharatlenshq.com/</loc><lastmod>{today}</lastmod><priority>1.0</priority><changefreq>daily</changefreq></url>',
        f'  <url><loc>https://bharatlenshq.com/privacy-policy.html</loc><lastmod>{today}</lastmod><priority>0.5</priority><changefreq>monthly</changefreq></url>',
        f'  <url><loc>https://bharatlenshq.com/terms-and-conditions.html</loc><lastmod>{today}</lastmod><priority>0.5</priority><changefreq>monthly</changefreq></url>',
        f'  <url><loc>https://bharatlenshq.com/refund-policy.html</loc><lastmod>{today}</lastmod><priority>0.5</priority><changefreq>monthly</changefreq></url>',
        f'  <url><loc>https://bharatlenshq.com/shipping-policy.html</loc><lastmod>{today}</lastmod><priority>0.5</priority><changefreq>monthly</changefreq></url>',
        f'  <url><loc>https://bharatlenshq.com/contact.html</loc><lastmod>{today}</lastmod><priority>0.6</priority><changefreq>monthly</changefreq></url>',
    ]
    for a in articles:
        lines.append(
            f'  <url><loc>https://bharatlenshq.com/#article/{a["id"]}</loc><lastmod>{a.get("date", today)}</lastmod><priority>0.9</priority></url>'
        )
    lines.append('</urlset>')
    with open(SITEMAP_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main():
    p = argparse.ArgumentParser(description="BharatLens HQ Zero-Click Website & Store Publisher")
    p.add_argument("--articles-json", help="JSON file containing 1-2 new article objects")
    p.add_argument("--product-json", help="JSON file containing 1+ new BharatLens HQ Store product object(s)")
    p.add_argument("--rebuild-sitemap-only", action="store_true", help="Only rebuild sitemap.xml")
    p.add_argument("--no-push", action="store_true", help="Update locally without git push")
    args = p.parse_args()

    with open(ARTICLES_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    added_articles = []
    added_products = []
    files_to_add = ["sitemap.xml"]

    if args.articles_json:
        with open(args.articles_json, "r", encoding="utf-8") as f:
            incoming = json.load(f)
        if isinstance(incoming, dict):
            incoming = [incoming]
        existing_ids = {a["id"] for a in data["articles"]}
        for art in reversed(incoming):
            if art["id"] in existing_ids:
                data["articles"] = [art if a["id"] == art["id"] else a for a in data["articles"]]
            else:
                for a in data["articles"]:
                    a["featured"] = False
                art["featured"] = True
                data["articles"].insert(0, art)
            added_articles.append(art["id"])
        data["site"]["lastUpdated"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%S+05:30")
        with open(ARTICLES_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        files_to_add.append("data/articles.json")

    if args.product_json and os.path.exists(STORE_PATH):
        with open(STORE_PATH, "r", encoding="utf-8") as f:
            store = json.load(f)
        with open(args.product_json, "r", encoding="utf-8") as f:
            inc_prod = json.load(f)
        if isinstance(inc_prod, dict):
            inc_prod = [inc_prod]
        existing_pids = {x["id"] for x in store.get("products", [])}
        for prod in reversed(inc_prod):
            if prod["id"] in existing_pids:
                store["products"] = [prod if x["id"] == prod["id"] else x for x in store["products"]]
            else:
                store.setdefault("products", []).insert(0, prod)
            added_products.append(prod["id"])
        store["lastUpdated"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%S+05:30")
        with open(STORE_PATH, "w", encoding="utf-8") as f:
            json.dump(store, f, ensure_ascii=False, indent=2)
        files_to_add.append("data/store_catalog.json")

    rebuild_sitemap(data["articles"])

    if not args.no_push and not args.rebuild_sitemap_only:
        subprocess.run(["git", "add", *files_to_add], cwd=WEB_DIR, check=True)
        msg = f"Auto-publish {len(added_articles)} article(s) & {len(added_products)} store product(s)"
        subprocess.run(["git", "commit", "-m", msg], cwd=WEB_DIR, check=True)
        subprocess.run(["git", "push", "origin", "main"], cwd=WEB_DIR, check=True)

    print(json.dumps({
        "status": "WEBSITE_AND_STORE_UPDATED",
        "added_articles": added_articles,
        "added_products": added_products,
        "total_articles": len(data["articles"]),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

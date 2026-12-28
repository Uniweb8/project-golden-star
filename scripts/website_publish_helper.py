"""
Project Golden Star — Zero-Click 5th-Platform Website & HQ Store Auto-Publisher (bharatlenshq.com)
- P0 Audit Directive #01 Upgraded (26 Dec 2026):
  1) Pre-renders CLEAN STATIC HTML SEO PAGES for EVERY article (`/articles/<slug>/index.html`)
     and `/store/index.html` with unique <title>, <meta description>, NewsArticle JSON-LD,
     1200x675+ og:image, canonical URL, and full Googlebot-crawlable <article> markup!
  2) Rebuilds `sitemap.xml` using 100% CLEAN HASH-FREE URLs (`https://bharatlenshq.com/articles/<slug>/`)
     so Google Search Console & Google Discover index all 28+ articles instead of only 1 homepage!
- Usage:
    python scripts/website_publish_helper.py --rebuild-static
    python scripts/website_publish_helper.py --articles-json "new_2_articles.json" [--product-json "new_product.json"]
"""
import argparse
import html
import json
import os
import subprocess
from datetime import datetime

WEB_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\BharatLens-Web"
ARTICLES_PATH = os.path.join(WEB_DIR, "data", "articles.json")
STORE_PATH = os.path.join(WEB_DIR, "data", "store_catalog.json")
SITEMAP_PATH = os.path.join(WEB_DIR, "sitemap.xml")
BASE_URL = "https://bharatlenshq.com"


def render_static_article_page(a: dict, all_articles: list = None) -> str:
    slug = a["id"]
    clean_url = f"{BASE_URL}/articles/{slug}/"
    spa_url = f"{BASE_URL}/#article/{slug}"
    title = a.get("title", "BharatLens HQ Report")
    title_hi = a.get("titleHi", "")
    summary = a.get("summary", "")
    date_str = a.get("date", datetime.now().strftime("%Y-%m-%d"))
    cat = a.get("category", "Analysis")
    series = a.get("series", "BharatLens HQ")
    read_time = a.get("readTime", "5 min read")
    cover = a.get("cover", "/assets/icon-512.png")
    og_img = cover if cover.startswith("http") else (BASE_URL + (cover if cover.startswith("/") else "/" + cover))

    json_ld = {
        "@context": "https://schema.org",
        "@type": "NewsArticle",
        "headline": title[:110],
        "description": summary,
        "image": [og_img],
        "datePublished": f"{date_str}T08:30:00+05:30",
        "dateModified": f"{date_str}T08:30:00+05:30",
        "author": [{"@type": "Organization", "name": "BharatLens HQ Research Desk", "url": BASE_URL}],
        "publisher": {
            "@type": "Organization",
            "name": "BharatLens HQ",
            "alternateName": ["BharatLens Headquarter", "Bharat Lens", "BharatLens"],
            "knowsAbout": ["International News", "India Geopolitics", "Global Economy", "Indian Defense", "ISRO Space", "Infrastructure Intelligence", "World Affairs", "Policy Analysis"],
            "logo": {"@type": "ImageObject", "url": f"{BASE_URL}/assets/icon-512.png"}
        },
        "mainEntityOfPage": {"@type": "WebPage", "@id": clean_url},
        "articleSection": cat,
    }

    stats_html = ""
    if a.get("keyStats"):
        cells = "".join(
            f"<div class='stat'><div class='s-val'>{html.escape(str(s.get('value','')))}</div><div class='s-lbl'>{html.escape(str(s.get('label','')))}</div></div>"
            for s in a["keyStats"]
        )
        stats_html = f"<div class='stats-grid'>{cells}</div>"

    secs_html = "".join(
        f"<section><h2>{html.escape(str(sec.get('heading','')))}</h2><p>{html.escape(str(sec.get('body','')))}</p></section>"
        for sec in a.get("sections", [])
    )
    srcs_html = ", ".join(html.escape(str(x)) for x in a.get("sources", []))

    # Internal Topic-Cluster SEO Linking (3 Related BharatLens Articles — boosts Google crawl depth & Discover!)
    related_html = ""
    if all_articles:
        others = [x for x in all_articles if x.get("id") != slug]
        same_cat = [x for x in others if x.get("category") == cat]
        picks = (same_cat + [x for x in others if x not in same_cat])[:3]
        if picks:
            rcards = "".join(
                f"<a class='rel-card' href='{BASE_URL}/articles/{x['id']}/'><div class='rel-cat'>{html.escape(str(x.get('category','Briefing')))}</div><div class='rel-t'>{html.escape(str(x.get('title','')))}</div></a>"
                for x in picks
            )
            related_html = f"<section class='rel-wrap'><h2>Related BharatLens HQ Briefings</h2><div class='rel-grid'>{rcards}</div></section>"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(title)} | BharatLens HQ</title>
  <meta name="description" content="{html.escape(summary)}" />
  <meta name="robots" content="index, follow, max-image-preview:large" />
  <!-- Google Analytics 4 (GA4) — BharatLens HQ Web (Real Human & Enhanced Measurement) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-1Z95RZBN94"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-1Z95RZBN94');</script>
  <link rel="icon" href="/favicon.ico?v=6" sizes="any" />
  <link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon-48.png?v=6" />
  <link rel="icon" type="image/png" sizes="192x192" href="/assets/icon-192.png?v=6" />
  <link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png?v=6" />
  <link rel="canonical" href="{clean_url}" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="BharatLens HQ" />
  <meta property="og:title" content="{html.escape(title)}" />
  <meta property="og:description" content="{html.escape(summary)}" />
  <meta property="og:url" content="{clean_url}" />
  <meta property="og:image" content="{og_img}" />
  <meta property="og:image:width" content="1280" />
  <meta property="og:image:height" content="720" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:site" content="@BharatLens_HQ" />
  <meta name="twitter:title" content="{html.escape(title)}" />
  <meta name="twitter:description" content="{html.escape(summary)}" />
  <meta name="twitter:image" content="{og_img}" />
  <script type="application/ld+json">{json.dumps(json_ld, ensure_ascii=False)}</script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700;800&family=Plus+Jakarta+Sans:wght@400;600;700&family=Noto+Sans+Devanagari:wght@500;700&display=swap" rel="stylesheet" />
  <style>
    *{{box-sizing:border-box;margin:0;padding:0;}}
    body{{font-family:'Plus Jakarta Sans','Noto Sans Devanagari',sans-serif;background:#F8FAFC;color:#0F233C;line-height:1.68;}}
    header{{background:#0B2545;color:#fff;padding:14px 20px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;}}
    header a{{color:#fff;text-decoration:none;font-weight:700;font-size:14px;}}
    .brand{{font-family:'Outfit',sans-serif;font-size:20px;letter-spacing:.3px;}}
    nav{{display:flex;gap:16px;flex-wrap:wrap;}}
    main{{max-width:860px;margin:28px auto;padding:28px;background:#fff;border:1px solid #E2E8F0;border-radius:14px;box-shadow:0 4px 20px rgba(11,37,69,0.06);}}
    .kicker{{display:inline-block;background:#EFF6FF;color:#0B5ED7;border:1px solid #BFDBFE;padding:4px 12px;border-radius:99px;font-size:12px;font-weight:700;margin-bottom:12px;}}
    h1{{font-family:'Outfit',sans-serif;font-size:30px;line-height:1.22;color:#0B2545;margin-bottom:10px;}}
    .hi-sub{{font-size:18px;font-weight:700;color:#1E3A5F;border-left:4px solid #D97706;padding-left:12px;margin:10px 0 14px;}}
    .meta{{font-size:13px;color:#64748B;margin-bottom:18px;}}
    .hero-img{{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:10px;margin-bottom:20px;background:#0F172A;}}
    .summary{{font-size:16px;color:#334155;margin-bottom:20px;font-weight:600;}}
    .stats-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:18px 0 24px;}}
    .stat{{background:#F8FAFC;border:1px solid #CBD5E1;border-radius:10px;padding:14px;text-align:center;}}
    .s-val{{font-family:'Outfit',sans-serif;font-size:20px;font-weight:800;color:#0B2545;}}
    .s-lbl{{font-size:12px;color:#475569;margin-top:4px;font-weight:600;}}
    section{{margin:20px 0;}}
    section h2{{font-family:'Outfit',sans-serif;font-size:20px;color:#0B2545;margin-bottom:8px;}}
    section p{{font-size:15.5px;color:#1E293B;}}
    .cta-box{{margin-top:26px;padding:18px;background:#EFF6FF;border:1px solid #93C5FD;border-radius:10px;display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;}}
    .btn{{display:inline-block;background:#0B5ED7;color:#fff;padding:10px 18px;border-radius:8px;text-decoration:none;font-weight:700;font-size:14px;}}
    .btn.alt{{background:#0B2545;}}
    .sources{{margin-top:18px;font-size:13px;color:#64748B;border-top:1px solid #E2E8F0;padding-top:12px;}}
    .rel-wrap{{margin-top:26px;padding-top:18px;border-top:1px solid #E2E8F0;}}
    .rel-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-top:12px;}}
    .rel-card{{display:block;padding:14px;background:#F8FAFC;border:1px solid #CBD5E1;border-radius:10px;text-decoration:none;color:#0B2545;}}
    .rel-card:hover{{border-color:#0B5ED7;background:#EFF6FF;}}
    .rel-cat{{font-size:11px;font-weight:800;color:#B45309;text-transform:uppercase;margin-bottom:4px;}}
    .rel-t{{font-size:14px;font-weight:700;line-height:1.38;}}
    footer{{text-align:center;padding:24px;font-size:13px;color:#64748B;}}
  </style>
</head>
<body>
  <header>
    <a class="brand" href="{BASE_URL}/">BharatLens HQ</a>
    <nav>
      <a href="{BASE_URL}/">All Reports</a>
      <a href="{BASE_URL}/tracker.html">Live Tracker</a>
      <a href="{BASE_URL}/compare.html">India vs World</a>
      <a href="{BASE_URL}/store/">HQ Store &amp; Kits</a>
      <a href="{BASE_URL}/grievance.html">Grievance</a>
    </nav>
  </header>
  <main>
    <article>
      <div class="kicker">{html.escape(cat)} &bull; {html.escape(series)} &bull; {html.escape(date_str)} &bull; {html.escape(read_time)}</div>
      <h1>{html.escape(title)}</h1>
      <div class="meta">By BharatLens HQ Research Desk &bull; Verified Primary-Source Global Intelligence &bull; contact@bharatlenshq.com</div>
      <img class="hero-img" src="{og_img}" alt="{html.escape(title)}" width="1280" height="720" loading="eager" />
      <p class="summary">{html.escape(summary)}</p>
      {stats_html}
      {secs_html}
      <div class="cta-box">
        <div><strong>Download 6-Page Global Intelligence Dossier PDF (&#8377;19 Launch Offer — 35% OFF)</strong><br/><span style="font-size:13px;color:#475569;">Dual INR/USD analytics, inline SVG charts, Strategic Risk Radar &amp; 2030 ROI Forecast.</span></div>
        <div style="display:flex;gap:10px;flex-wrap:wrap;">
          <a class="btn" href="{BASE_URL}/#store">Open BharatLens HQ Store</a>
          <a class="btn alt" href="{spa_url}">Interactive View</a>
        </div>
      </div>
      {related_html}
      <div class="sources"><strong>Primary Sources:</strong> {srcs_html or 'Official Government / PIB Releases'}</div>
    </article>
  </main>
  <footer>&copy; 2026 BharatLens HQ (bharatlenshq.com). All Rights Reserved. Protected under Indian Copyright Act, 1957.</footer>
  <script src="/js/article-engage.js?v=1.0" defer></script>
  <script src="/js/support-chatbot.js?v=1.0"></script>
</body>
</html>
"""


def render_static_store_page(products: list) -> str:
    cards = ""
    for p in products:
        title = html.escape(str(p.get("shortTitle") or p.get("title", "")))
        summary = html.escape(str(p.get("summary", "")))
        price = p.get("priceInr", p.get("price", 0))
        price_lbl = "FREE" if p.get("isFree") or price == 0 else f"&#8377;{price}"
        cards += f"<div class='card'><h3>{title}</h3><p>{summary}</p><div class='price'>{price_lbl} &bull; <a href='{BASE_URL}/#store'>View in Interactive Store &rarr;</a></div></div>"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>BharatLens HQ Store — Global Intelligence Dossiers, Quick-Sheets &amp; Research PDFs</title>
  <meta name="description" content="Browse official BharatLens HQ Global Intelligence Dossiers, ₹5 Executive Quick-Sheets, software kits, and verified research reports (Flat 35% OFF Launch Offer)." />
  <link rel="canonical" href="{BASE_URL}/store/" />
  <!-- Google Analytics 4 (GA4) — BharatLens HQ Web -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-1Z95RZBN94"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-1Z95RZBN94');</script>
  <meta property="og:title" content="BharatLens HQ Store — Official Digital &amp; Print Storefront" />
  <meta property="og:description" content="Download verified A4 UPSC Analysis Report PDFs, software kits &amp; research dossiers." />
  <meta property="og:url" content="{BASE_URL}/store/" />
  <meta property="og:image" content="{BASE_URL}/assets/icon-512.png" />
  <style>
    body{{font-family:system-ui,sans-serif;background:#F8FAFC;color:#0F233C;margin:0;padding:0;}}
    header{{background:#0B2545;color:#fff;padding:14px 24px;display:flex;justify-content:space-between;align-items:center;}}
    header a{{color:#fff;text-decoration:none;font-weight:700;margin-left:16px;}}
    main{{max-width:1020px;margin:28px auto;padding:0 20px;}}
    .grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:16px;margin-top:20px;}}
    .card{{background:#fff;border:1px solid #CBD5E1;border-radius:10px;padding:18px;}}
    .card h3{{margin:0 0 8px;color:#0B2545;font-size:17px;}}
    .card p{{font-size:14px;color:#475569;margin:0 0 12px;}}
    .price{{font-weight:700;color:#059669;font-size:14px;}}
    .price a{{color:#0B5ED7;text-decoration:none;}}
  </style>
</head>
<body>
  <header><strong>BharatLens HQ Store</strong><div><a href="{BASE_URL}/">Home</a><a href="{BASE_URL}/#store">Interactive Store &amp; Search</a></div></header>
  <main>
    <h1>BharatLens HQ Official Store ({len(products)} Products)</h1>
    <p>Instant A4 Print-Ready UPSC Analysis Report PDFs, Software Kits &amp; Research Services. <a href="{BASE_URL}/#store"><strong>Launch Full Interactive Store with Keyword Search &rarr;</strong></a></p>
    <div class="grid">{cards}</div>
  </main>
</body>
</html>
"""


def rebuild_static_and_sitemap(articles: list, products: list = None):
    today = datetime.now().strftime("%Y-%m-%d")
    art_root = os.path.join(WEB_DIR, "articles")
    os.makedirs(art_root, exist_ok=True)
    generated = []
    for a in articles:
        slug_dir = os.path.join(art_root, a["id"])
        os.makedirs(slug_dir, exist_ok=True)
        out_html = os.path.join(slug_dir, "index.html")
        with open(out_html, "w", encoding="utf-8") as f:
            f.write(render_static_article_page(a, articles))
        generated.append(f"articles/{a['id']}/index.html")

    store_dir = os.path.join(WEB_DIR, "store")
    os.makedirs(store_dir, exist_ok=True)
    with open(os.path.join(store_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(render_static_store_page(products or []))
    generated.append("store/index.html")

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
        f'  <url><loc>{BASE_URL}/</loc><lastmod>{today}</lastmod><priority>1.0</priority><changefreq>daily</changefreq></url>',
        f'  <url><loc>{BASE_URL}/tracker.html</loc><lastmod>{today}</lastmod><priority>0.95</priority><changefreq>daily</changefreq></url>',
        f'  <url><loc>{BASE_URL}/compare.html</loc><lastmod>{today}</lastmod><priority>0.95</priority><changefreq>weekly</changefreq></url>',
        f'  <url><loc>{BASE_URL}/store/</loc><lastmod>{today}</lastmod><priority>0.9</priority><changefreq>daily</changefreq></url>',
        f'  <url><loc>{BASE_URL}/privacy-policy.html</loc><lastmod>{today}</lastmod><priority>0.5</priority><changefreq>monthly</changefreq></url>',
        f'  <url><loc>{BASE_URL}/terms-and-conditions.html</loc><lastmod>{today}</lastmod><priority>0.5</priority><changefreq>monthly</changefreq></url>',
        f'  <url><loc>{BASE_URL}/refund-policy.html</loc><lastmod>{today}</lastmod><priority>0.5</priority><changefreq>monthly</changefreq></url>',
        f'  <url><loc>{BASE_URL}/shipping-policy.html</loc><lastmod>{today}</lastmod><priority>0.5</priority><changefreq>monthly</changefreq></url>',
        f'  <url><loc>{BASE_URL}/contact.html</loc><lastmod>{today}</lastmod><priority>0.6</priority><changefreq>monthly</changefreq></url>',
        f'  <url><loc>{BASE_URL}/about.html</loc><lastmod>{today}</lastmod><priority>0.7</priority><changefreq>monthly</changefreq></url>',
        f'  <url><loc>{BASE_URL}/tools.html</loc><lastmod>{today}</lastmod><priority>0.8</priority><changefreq>weekly</changefreq></url>',
        f'  <url><loc>{BASE_URL}/grievance.html</loc><lastmod>{today}</lastmod><priority>0.6</priority><changefreq>monthly</changefreq></url>',
    ]
    for a in articles:
        lines.append(
            f'  <url><loc>{BASE_URL}/articles/{a["id"]}/</loc><lastmod>{a.get("date", today)}</lastmod><priority>0.9</priority></url>'
        )
    lines.append('</urlset>')
    with open(SITEMAP_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return generated


def main():
    p = argparse.ArgumentParser(description="BharatLens HQ Zero-Click Website & Store Publisher (Clean Static SEO)")
    p.add_argument("--articles-json", help="JSON file containing 1-2 new article objects")
    p.add_argument("--product-json", help="JSON file containing 1+ new BharatLens HQ Store product object(s)")
    p.add_argument("--rebuild-static", action="store_true", help="Pre-render all static /articles/<slug>/ & /store/ pages and clean sitemap.xml")
    p.add_argument("--rebuild-sitemap-only", action="store_true", help="Alias for --rebuild-static")
    p.add_argument("--no-push", action="store_true", help="Update locally without git push")
    args = p.parse_args()

    with open(ARTICLES_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    store = json.load(open(STORE_PATH, "r", encoding="utf-8")) if os.path.exists(STORE_PATH) else {"products": []}

    added_articles = []
    added_products = []
    files_to_add = ["sitemap.xml", "articles", "store", "notes", "kits", "assets/covers"]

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

    generated = rebuild_static_and_sitemap(data["articles"], store.get("products", []))

    if not args.no_push and not args.rebuild_sitemap_only:
        subprocess.run(["git", "add", *files_to_add], cwd=WEB_DIR, check=True)
        msg = (
            f"P0 SEO Upgrade: Pre-render {len(data['articles'])} static /articles/<slug>/ pages, /store/ & clean sitemap.xml"
            if args.rebuild_static and not added_articles
            else f"Auto-publish {len(added_articles)} article(s) & {len(added_products)} store product(s) + clean static SEO pages"
        )
        subprocess.run(["git", "commit", "-m", msg], cwd=WEB_DIR, check=True)
        subprocess.run(["git", "push", "origin", "main"], cwd=WEB_DIR, check=True)

    print(json.dumps({
        "status": "WEBSITE_AND_STORE_UPDATED",
        "added_articles": added_articles,
        "added_products": added_products,
        "total_articles": len(data["articles"]),
        "static_pages_generated": len(generated),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

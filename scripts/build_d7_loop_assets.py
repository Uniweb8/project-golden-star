"""
BharatLens HQ — Day 7 Unified Multi-Asset Loop Generator
For any Day 7 Loop spec JSON, generates:
  1. 6-Page Economist/McKinsey Global Intelligence Dossier PDF (saved in BharatLens-Web/notes/)
  2. 4-File Time-Saver Research Kit ZIP (saved in BharatLens-Web/kits/ — alongside the ₹19 PDF!)
  3. 4x5 (1080x1350) Anti-Ad Viral Newsroom Infographic PNG (bright top photo, clean bold typography!)
  4. 16:9 Cover JPGs for the 2 Deep-Dive Website Articles (saved in BharatLens-Web/assets/covers/)
  5. Website Articles JSON + Store Catalog Products JSON (BOTH ₹19 PDF Note + ₹29 4-File Research Kit!)
"""
import argparse, base64, html, json, os, shutil, sys
from PIL import Image
from playwright.sync_api import sync_playwright

PROJ = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
WEB = r"C:\Users\HP\.gemini\antigravity\scratch\BharatLens-Web"
sys.path.insert(0, os.path.join(PROJ, "scripts"))
import build_research_kit


def prep_16x9_cover(src_img, dst_jpg):
    os.makedirs(os.path.dirname(dst_jpg), exist_ok=True)
    im = Image.open(src_img).convert("RGB")
    tw, th = 1280, 720
    iw, ih = im.size
    if iw / ih > tw / th:
        nw = int(ih * tw / th); left = (iw - nw) // 2
        im = im.crop((left, 0, left + nw, ih)).resize((tw, th), Image.LANCZOS)
    else:
        nh = int(iw * th / tw); top = (ih - nh) // 2
        im = im.crop((0, top, iw, top + nh)).resize((tw, th), Image.LANCZOS)
    im.save(dst_jpg, "JPEG", quality=92)


def build_all_loop_assets(spec_path):
    sp = json.load(open(spec_path, encoding="utf-8"))
    work = sp["work_dir"]
    out_dir = sp["out_dir"]
    os.makedirs(work, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)

    # 1. Covers for 2 articles
    cov1_rel = f"/assets/covers/{sp['loop_tag']}_art1_cover.jpg"
    cov2_rel = f"/assets/covers/{sp['loop_tag']}_art2_cover.jpg"
    prep_16x9_cover(sp["cover1_src"], os.path.join(WEB, cov1_rel.lstrip("/").replace("/", os.sep)))
    prep_16x9_cover(sp["cover2_src"], os.path.join(WEB, cov2_rel.lstrip("/").replace("/", os.sep)))

    # 2. 4x5 Viral Newsroom Infographic (Bright top 58% photo, warm newsroom bottom card, zero dark SaaS ad look!)
    hero_b64 = "data:image/jpeg;base64," + base64.b64encode(open(sp["cover1_src"], "rb").read()).decode("ascii")
    inf_kpis = "".join(
        f"<div class='ik'><div class='iv'>{html.escape(k['val'])}</div><div class='il'>{html.escape(k['lbl'])}</div></div>"
        for k in sp["infographic"]["kpis"]
    )
    inf_html = f"""<!DOCTYPE html><html><head><meta charset="UTF-8">
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@800;900&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">
    <style>
      *{{box-sizing:border-box;margin:0;padding:0;}}
      body{{width:1080px;height:1350px;background:#FFFBF0;font-family:'Outfit','Plus Jakarta Sans',sans-serif;overflow:hidden;position:relative;}}
      .photo{{position:absolute;top:0;left:0;width:1080px;height:780px;object-fit:cover;filter:contrast(1.08) saturate(1.12);}}
      .fade{{position:absolute;top:380px;left:0;width:1080px;height:420px;background:linear-gradient(180deg, transparent 0%, rgba(11,37,69,0.88) 70%, #0B2545 100%);}}
      .top-pill{{position:absolute;top:36px;left:42px;background:#FACC15;color:#0B2545;font-size:20px;font-weight:900;padding:8px 18px;border-radius:8px;letter-spacing:1.2px;box-shadow:0 6px 18px rgba(0,0,0,0.3);}}
      .brand-r{{position:absolute;top:36px;right:42px;background:rgba(11,37,69,0.88);color:#fff;font-size:19px;font-weight:800;padding:8px 16px;border-radius:8px;letter-spacing:1px;}}
      .sheet{{position:absolute;bottom:0;left:0;right:0;height:625px;background:#0B2545;color:#fff;padding:34px 48px 28px;border-top:8px solid {sp['infographic'].get('accent','#FACC15')};display:flex;flex-direction:column;justify-content:space-between;}}
      h1{{font-size:52px;font-weight:900;line-height:1.08;color:#FFFFFF;}}
      h1 span{{background:#FACC15;color:#0B2545;padding:0 10px;border-radius:6px;}}
      .sub{{font-family:'Plus Jakarta Sans',sans-serif;font-size:23px;font-weight:600;color:#CBD5E1;margin-top:12px;line-height:1.38;}}
      .kpis{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:18px;}}
      .ik{{background:rgba(255,255,255,0.08);border:1.5px solid rgba(255,255,255,0.18);border-top:5px solid {sp['infographic'].get('accent','#10B981')};border-radius:12px;padding:18px 16px;text-align:center;}}
      .iv{{font-size:36px;font-weight:900;color:#FACC15;}}
      .il{{font-family:'Plus Jakarta Sans',sans-serif;font-size:15px;font-weight:700;color:#E2E8F0;margin-top:4px;}}
      .foot{{display:flex;justify-content:space-between;align-items:center;border-top:1px solid rgba(255,255,255,0.16);padding-top:14px;font-family:'Plus Jakarta Sans',sans-serif;font-size:17px;font-weight:700;color:#94A3B8;}}
      .foot strong{{color:#A7F3D0;}}
    </style></head><body>
      <img class="photo" src="{hero_b64}" />
      <div class="fade"></div>
      <div class="top-pill">{html.escape(sp['infographic']['tag'])}</div>
      <div class="brand-r">@BharatLens_HQ</div>
      <div class="sheet">
        <div>
          <h1>{sp['infographic']['headline_html']}</h1>
          <div class="sub">{html.escape(sp['infographic']['sub'])}</div>
          <div class="kpis">{inf_kpis}</div>
        </div>
        <div class="foot"><span>✓ {html.escape(sp['source_stamp'])}</span><strong>bharatlenshq.com</strong></div>
      </div>
    </body></html>"""

    # 3. 6-Page Economist/McKinsey Global Intelligence Dossier PDF
    pages_html = ""
    for pi, pg in enumerate(sp["pdf"]["pages"], 1):
        rows_h = ""
        if pg.get("table"):
            ths = "".join(f"<th>{html.escape(h)}</th>" for h in pg["table"]["headers"])
            trs = "".join("<tr>" + "".join(f"<td>{html.escape(str(c))}</td>" for c in r) + "</tr>" for r in pg["table"]["rows"])
            rows_h = f"<table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>"
        blts = "".join(f"<li>{html.escape(b)}</li>" for b in pg.get("bullets", []))
        pages_html += f"""
        <section class="page">
          <div class="p-head"><span>BHARAT LENS HQ • GLOBAL INTELLIGENCE DOSSIER #{sp['dossier_num']}</span><span>PAGE {pi} / {len(sp['pdf']['pages'])}</span></div>
          <div class="p-kicker">{html.escape(pg['kicker'])}</div>
          <h2>{html.escape(pg['title'])}</h2>
          <p class="lead">{html.escape(pg['lead'])}</p>
          {rows_h}
          <ul>{blts}</ul>
          <div class="p-box"><strong>Strategic Takeaway:</strong> {html.escape(pg['takeaway'])}</div>
          <div class="p-foot"><span>✓ Citation-Grade Proof: {html.escape(sp['source_stamp'])}</span><span>bharatlenshq.com • © 2026 BharatLens HQ</span></div>
        </section>"""

    pdf_html = f"""<!DOCTYPE html><html><head><meta charset="UTF-8">
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700;800;900&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
    <style>
      @page {{ size: A4; margin: 0; }}
      *{{box-sizing:border-box;margin:0;padding:0;}}
      body{{font-family:'Plus Jakarta Sans',sans-serif;color:#0F172A;background:#fff;}}
      .page{{width:210mm;height:297mm;padding:18mm 18mm 16mm;page-break-after:always;display:flex;flex-direction:column;position:relative;}}
      .p-head{{display:flex;justify-content:space-between;border-bottom:3px solid #0B2545;padding-bottom:8px;font-family:'Outfit',sans-serif;font-size:10pt;font-weight:800;color:#0B2545;letter-spacing:.8px;}}
      .p-kicker{{margin-top:16px;display:inline-block;background:#EFF6FF;color:#1D4ED8;border:1px solid #BFDBFE;padding:4px 12px;border-radius:99px;font-size:9pt;font-weight:800;align-self:flex-start;}}
      h2{{font-family:'Outfit',sans-serif;font-size:21pt;color:#0B2545;margin:10px 0 10px;line-height:1.18;}}
      .lead{{font-size:10.5pt;color:#334155;line-height:1.62;margin-bottom:14px;}}
      table{{width:100%;border-collapse:collapse;margin:10px 0 16px;font-size:9.5pt;}}
      th{{background:#0B2545;color:#FACC15;text-align:left;padding:8px 10px;font-weight:800;}}
      td{{border-bottom:1px solid #CBD5E1;padding:8px 10px;color:#1E293B;}}
      tr:nth-child(even) td{{background:#F8FAFC;}}
      ul{{margin:8px 0 16px 18px;}}
      li{{font-size:10pt;color:#1E293B;line-height:1.58;margin-bottom:7px;}}
      .p-box{{margin-top:auto;background:#ECFDF5;border:1.5px solid #6EE7B7;border-left:6px solid #059669;border-radius:8px;padding:12px 14px;font-size:9.8pt;color:#065F46;line-height:1.5;}}
      .p-foot{{margin-top:14px;border-top:1px solid #E2E8F0;padding-top:8px;display:flex;justify-content:space-between;font-size:8.5pt;color:#64748B;font-weight:700;}}
    </style></head><body>{pages_html}</body></html>"""

    inf_html_p = os.path.join(work, "infographic.html")
    pdf_html_p = os.path.join(work, "dossier.html")
    open(inf_html_p, "w", encoding="utf-8").write(inf_html)
    open(pdf_html_p, "w", encoding="utf-8").write(pdf_html)

    inf_png = os.path.join(out_dir, f"{sp['loop_tag']}_Infographic_4x5_IG_FB.png")
    pdf_web_name = sp["pdf"]["filename"]
    pdf_web_path = os.path.join(WEB, "notes", pdf_web_name)
    pdf_out_copy = os.path.join(out_dir, pdf_web_name)

    with sync_playwright() as p:
        b = p.chromium.launch()
        pg1 = b.new_page(viewport={"width": 1080, "height": 1350})
        pg1.goto("file:///" + inf_html_p.replace("\\", "/"), wait_until="networkidle")
        pg1.screenshot(path=inf_png)
        pg2 = b.new_page()
        pg2.goto("file:///" + pdf_html_p.replace("\\", "/"), wait_until="networkidle")
        pg2.pdf(path=pdf_web_path, format="A4", print_background=True)
        b.close()
    shutil.copy2(pdf_web_path, pdf_out_copy)

    # 4. Build 4-File Time-Saver Research Kit ZIP (Phase 2 Moat — ALONGSIDE the ₹19 PDF!)
    kit_spec = sp["research_kit"]
    kit_spec["pdf_path"] = pdf_web_path
    kit_spec["source_stamp"] = sp["source_stamp"]
    kit_res = build_research_kit.build_kit_from_spec(kit_spec)

    # 5. Write Articles JSON + Store Products JSON (BOTH ₹19 PDF Note + ₹29 4-File Research Kit!)
    for a, cv in zip(sp["articles"], [cov1_rel, cov2_rel]):
        a["cover"] = cv
    arts_json_p = os.path.join(work, "articles_new.json")
    open(arts_json_p, "w", encoding="utf-8").write(json.dumps(sp["articles"], ensure_ascii=False, indent=2))

    prods = [
        {
            "id": sp["pdf"]["product_id"],
            "category": "soft-digital",
            "categoryName": "Soft Digital Products",
            "badge": f"GLOBAL DOSSIER #{sp['dossier_num']} • 35% OFF",
            "title": sp["pdf"]["product_title"],
            "shortTitle": sp["pdf"]["short_title"],
            "priceInr": 19, "price": 19, "mrpInr": 99, "mrp": 99,
            "format": "6-Page A4 Executive PDF • Dual INR/USD • Primary-Source Verified",
            "summary": sp["pdf"]["summary"],
            "description": sp["pdf"]["summary"],
            "cover": cov1_rel,
            "fileUrl": f"/notes/{pdf_web_name}",
            "previewUrl": f"/notes/{pdf_web_name}",
            "requiresShipping": False, "requiresBrief": False, "featured": True,
            "tags": sp["pdf"].get("tags", [])
        },
        {
            "id": sp["research_kit"]["product_id"],
            "category": "soft-digital",
            "categoryName": "Soft Digital Products",
            "badge": "🚀 4-FILE RESEARCH KIT • 35% OFF",
            "title": sp["research_kit"]["product_title"],
            "shortTitle": sp["research_kit"]["short_title"],
            "priceInr": 29, "price": 29, "mrpInr": 99, "mrp": 99,
            "format": "4-File Instant ZIP: 6-Page PDF + 1400×1800 HD Poster PNG + Excel CSV Dataset + 5-Slide Deck PDF",
            "summary": sp["research_kit"]["summary"],
            "description": sp["research_kit"]["summary"],
            "cover": kit_res["cover_url"],
            "fileUrl": kit_res["web_url"],
            "previewUrl": f"/notes/{pdf_web_name}",
            "requiresShipping": False, "requiresBrief": False, "featured": True,
            "tags": ["4-File Research Kit", "CSV Dataset", "5-Slide Deck", *sp["pdf"].get("tags", [])]
        }
    ]
    prods_json_p = os.path.join(work, "products_new.json")
    open(prods_json_p, "w", encoding="utf-8").write(json.dumps(prods, ensure_ascii=False, indent=2))

    res = {
        "infographic_png": inf_png,
        "pdf_web_path": pdf_web_path,
        "kit_zip": kit_res["zip_path"],
        "articles_json": arts_json_p,
        "products_json": prods_json_p,
    }
    print("D7_ASSETS_DONE", json.dumps(res), flush=True)
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    build_all_loop_assets(ap.parse_args().spec)

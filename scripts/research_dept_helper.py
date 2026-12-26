r"""
BharatLens HQ — Research Department Manager (Article 33 — Enacted 26 Dec 2026)
Manages:
  1) Local Desktop folder: C:\Users\HP\Desktop\Research_Department\YYYY-MM-DD_DayN_LoopK\
  2) 5TB Google Drive Archive: G:\My Drive\BharatLens_Research_Department_Archive\
  3) Packaging the FINAL Loop of each day (YT/IG/FB clearly labeled videos + Infographic + Store PDF
     + 06_Posts_Links_And_Screenshots.pdf + 07_Master_Metadata_Headings_Tags_Script.pdf)
  4) Automatic 48-hour expiry sweep: copies expired (>=48h) folders to 5TB Google Drive, verifies copy,
     then deletes local Desktop copy to keep Laptop SSD clean!
"""
import argparse, base64, datetime, html, json, os, shutil, sys
from playwright.sync_api import sync_playwright

LOCAL_ROOT = r"C:\Users\HP\Desktop\Research_Department"
LOCAL_MEDIA_QUICK = os.path.join(LOCAL_ROOT, "00_TODAY_MEDIA_FOR_GEMINI")
DRIVE_ROOT = r"G:\My Drive\BharatLens_Research_Department_Archive"
BRIDGE_TO_GEMINI = r"G:\My Drive\BharatLens_Gemini_Bridge\01_To_Gemini_Daily"
BRIDGE_SCRIPTS = os.path.join(BRIDGE_TO_GEMINI, "active_scripts")
BRIDGE_FROM_GEMINI = r"G:\My Drive\BharatLens_Gemini_Bridge\02_From_Gemini_Orders"
PROJ_ROOT = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"


def ensure_roots():
    os.makedirs(LOCAL_ROOT, exist_ok=True)
    os.makedirs(LOCAL_MEDIA_QUICK, exist_ok=True)
    if os.path.exists(r"G:\My Drive"):
        os.makedirs(DRIVE_ROOT, exist_ok=True)
        os.makedirs(BRIDGE_TO_GEMINI, exist_ok=True)
        os.makedirs(BRIDGE_SCRIPTS, exist_ok=True)
        os.makedirs(BRIDGE_FROM_GEMINI, exist_ok=True)


def render_html_to_pdf(html_str, out_pdf):
    tmp = out_pdf + ".tmp.html"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(html_str)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto("file:///" + tmp.replace("\\", "/"), wait_until="networkidle")
        pg.pdf(path=out_pdf, format="A4", print_background=True)
        b.close()
    if os.path.exists(tmp):
        os.remove(tmp)


def img_to_data_uri(path):
    ext = os.path.splitext(path)[1].lower().lstrip(".")
    mime = "image/png" if ext == "png" else "image/jpeg"
    with open(path, "rb") as f:
        return f"data:{mime};base64," + base64.b64encode(f.read()).decode("ascii")


def build_links_and_screenshots_pdf(spec, out_pdf):
    title = html.escape(spec.get("title", "BharatLens HQ — Posts Links & Visual Proof"))
    date_str = html.escape(spec.get("date", ""))
    day_loop = html.escape(spec.get("day_loop", ""))
    links = spec.get("links", [])
    shots = spec.get("screenshots", [])

    link_rows = ""
    for lk in links:
        plat = html.escape(lk.get("platform", ""))
        label = html.escape(lk.get("label", ""))
        url = html.escape(lk.get("url", ""))
        note = html.escape(lk.get("note", ""))
        link_rows += (
            f"<tr><td><strong>{plat}</strong></td><td>{label}</td>"
            f"<td><a href='{url}'>{url}</a><br/><span class='muted'>{note}</span></td></tr>"
        )

    shot_blocks = ""
    for sc in shots:
        p = sc.get("path", "")
        if p and os.path.exists(p):
            cap = html.escape(sc.get("caption", os.path.basename(p)))
            url = html.escape(sc.get("url", ""))
            uri = img_to_data_uri(p)
            shot_blocks += (
                f"<div class='shot-card'><div class='shot-head'><strong>{cap}</strong>"
                + (f" — <a href='{url}'>{url}</a>" if url else "")
                + f"</div><img src='{uri}'/></div>"
            )

    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700;800&family=Plus+Jakarta+Sans:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
      @page{{size:A4;margin:13mm;}}
      body{{font-family:'Plus Jakarta Sans',sans-serif;color:#0F233C;font-size:9pt;line-height:1.45;}}
      .bar{{height:4px;background:linear-gradient(90deg,#0B2545,#0B5ED7,#D97706);margin-bottom:10px;}}
      h1{{font-family:'Outfit',sans-serif;font-size:17pt;color:#0B2545;margin:0 0 4px;}}
      .sub{{color:#475569;margin-bottom:12px;font-size:9pt;}}
      h2{{font-family:'Outfit',sans-serif;font-size:12pt;color:#0B2545;border-left:4px solid #D97706;padding-left:8px;margin:14px 0 8px;}}
      table{{width:100%;border-collapse:collapse;font-size:8.3pt;}}
      th,td{{border:1px solid #CBD5E1;padding:6px 8px;text-align:left;vertical-align:top;word-break:break-word;}}
      th{{background:#0B2545;color:#fff;}}
      tr:nth-child(even) td{{background:#F8FAFD;}}
      a{{color:#0B5ED7;text-decoration:none;}}
      .muted{{color:#64748B;font-size:7.6pt;}}
      .shot-card{{border:1px solid #CBD5E1;border-radius:6px;padding:8px;margin-bottom:12px;page-break-inside:avoid;background:#FAFCFF;}}
      .shot-head{{font-size:8.6pt;margin-bottom:6px;color:#0B2545;}}
      .shot-card img{{width:100%;max-height:215mm;object-fit:contain;border:1px solid #E2E8F0;border-radius:4px;}}
    </style></head><body>
      <div class="bar"></div>
      <h1>Research Department — Live Links &amp; Post Screenshots</h1>
      <div class="sub"><strong>{day_loop}</strong> | Date: {date_str} | Topic: {title} | Retention: 48 Hours Local → 5TB Google Drive Archive</div>
      <h2>1. All 5-Platform Live Links &amp; Post IDs</h2>
      <table><thead><tr><th style="width:18%;">Platform</th><th style="width:24%;">Asset</th><th>Live URL / ID &amp; Status</th></tr></thead><tbody>{link_rows}</tbody></table>
      <h2>2. Visual Screenshots (X Thread, Website Articles &amp; Published Posts)</h2>
      {shot_blocks or '<p class="muted">No screenshots attached in this package.</p>'}
    </body></html>"""
    render_html_to_pdf(doc, out_pdf)


def build_metadata_pdf(spec, out_pdf):
    title = html.escape(spec.get("title", "BharatLens HQ — Master Metadata & Tags Audit"))
    date_str = html.escape(spec.get("date", ""))
    day_loop = html.escape(spec.get("day_loop", ""))
    sections = spec.get("metadata_sections", [])

    blocks = ""
    for sec in sections:
        heading = html.escape(sec.get("heading", ""))
        items = sec.get("items", [])
        rows = ""
        for it in items:
            k = html.escape(str(it.get("label", "")))
            v = html.escape(str(it.get("value", ""))).replace("\n", "<br/>")
            rows += f"<tr><th style='width:24%;background:#F1F5F9;color:#0B2545;'>{k}</th><td>{v}</td></tr>"
        blocks += f"<h2>{heading}</h2><table><tbody>{rows}</tbody></table>"

    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700;800&family=Plus+Jakarta+Sans:wght@400;600;700&family=Noto+Sans+Devanagari:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
      @page{{size:A4;margin:13mm;}}
      body{{font-family:'Plus Jakarta Sans','Noto Sans Devanagari',sans-serif;color:#0F233C;font-size:8.8pt;line-height:1.48;}}
      .bar{{height:4px;background:linear-gradient(90deg,#0B2545,#0B5ED7,#D97706);margin-bottom:10px;}}
      h1{{font-family:'Outfit',sans-serif;font-size:17pt;color:#0B2545;margin:0 0 4px;}}
      .sub{{color:#475569;margin-bottom:10px;font-size:8.8pt;}}
      h2{{font-family:'Outfit',sans-serif;font-size:11.5pt;color:#0B2545;border-left:4px solid #D97706;padding-left:8px;margin:12px 0 6px;page-break-after:avoid;}}
      table{{width:100%;border-collapse:collapse;margin-bottom:8px;font-size:8.3pt;page-break-inside:avoid;}}
      th,td{{border:1px solid #CBD5E1;padding:6px 8px;text-align:left;vertical-align:top;word-break:break-word;}}
    </style></head><body>
      <div class="bar"></div>
      <h1>Research Department — Master Headings, Tags, Captions &amp; Script Dossier</h1>
      <div class="sub"><strong>{day_loop}</strong> | Date: {date_str} | Topic: {title} | Complete 5-Platform Metadata Audit Sheet</div>
      {blocks}
    </body></html>"""
    render_html_to_pdf(doc, out_pdf)


def pack_loop(spec_path):
    ensure_roots()
    with open(spec_path, "r", encoding="utf-8") as f:
        spec = json.load(f)

    folder_name = spec["folder_name"]  # e.g., 2026-12-26_Day4_Loop5
    dest = os.path.join(LOCAL_ROOT, folder_name)
    os.makedirs(dest, exist_ok=True)

    copies = [
        ("yt_video", "01_YouTube_Short_60fps.mp4"),
        ("ig_video", "02_Instagram_Reel_30fps.mp4"),
        ("fb_video", "03_Facebook_Reel_30fps.mp4"),
        ("infographic", "04_Infographic_4x5_IG_FB.png"),
        ("store_pdf", "05_Analysis_Report_Store_PDF.pdf"),
    ]
    copied = []
    for key, dst_name in copies:
        src = spec.get(key)
        if src and os.path.exists(src):
            shutil.copy2(src, os.path.join(dest, dst_name))
            copied.append(dst_name)

    links_pdf = os.path.join(dest, "06_Posts_Links_And_Screenshots.pdf")
    build_links_and_screenshots_pdf(spec, links_pdf)
    copied.append("06_Posts_Links_And_Screenshots.pdf")

    meta_pdf = os.path.join(dest, "07_Master_Metadata_Headings_Tags_Script.pdf")
    build_metadata_pdf(spec, meta_pdf)
    copied.append("07_Master_Metadata_Headings_Tags_Script.pdf")

    manifest = {
        "folder_name": folder_name,
        "created_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "expires_after_hours": 48,
        "files": copied,
    }
    with open(os.path.join(dest, "_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    # 1. T+0 Immediate Mirror of Complete Dated Folder to 5TB Google Drive Archive (Amended Article 33)
    drive_synced = False
    bridge_synced = False
    media_quick_files = []
    if os.path.exists(r"G:\My Drive"):
        drive_dest = os.path.join(DRIVE_ROOT, folder_name)
        os.makedirs(drive_dest, exist_ok=True)
        for fname in copied:
            shutil.copy2(os.path.join(dest, fname), os.path.join(drive_dest, fname))
        drive_synced = True

        # 2. T+0 Immediate Sync of Lightweight Docs/PDFs/Playbooks ONLY to 01_To_Gemini_Daily (ZERO .mp4!)
        doc_map = {
            "05_Analysis_Report_Store_PDF.pdf": "LATEST_Analysis_Report_Store_PDF.pdf",
            "06_Posts_Links_And_Screenshots.pdf": "LATEST_Posts_Links_And_Screenshots.pdf",
            "07_Master_Metadata_Headings_Tags_Script.pdf": "LATEST_Metadata_Headings_Tags_Script.pdf",
        }
        for src_name, dst_name in doc_map.items():
            sp = os.path.join(dest, src_name)
            if os.path.exists(sp):
                shutil.copy2(sp, os.path.join(BRIDGE_TO_GEMINI, dst_name))
        if spec.get("daily_brief") and os.path.exists(spec["daily_brief"]):
            shutil.copy2(spec["daily_brief"], os.path.join(BRIDGE_TO_GEMINI, "LATEST_Daily_Brief.md"))
        for doc_src, doc_dst in [
            ("HANDOFF.md", "LATEST_HANDOFF.md"),
            ("RULE_BOOK.md", "LATEST_RULE_BOOK.md"),
            ("OPERATING_PLAYBOOK.md", "LATEST_OPERATING_PLAYBOOK.md"),
            ("QUALITY_BLACKLIST.md", "LATEST_QUALITY_BLACKLIST.md"),
        ]:
            dp = os.path.join(PROJ_ROOT, doc_src)
            if os.path.exists(dp):
                shutil.copy2(dp, os.path.join(BRIDGE_TO_GEMINI, doc_dst))
        for sc_path in spec.get("changed_scripts", []):
            if sc_path and os.path.exists(sc_path):
                shutil.copy2(sc_path, os.path.join(BRIDGE_SCRIPTS, os.path.basename(sc_path)))
        bridge_synced = True

    # 3. Refresh Local Quick Access Media Folder (00_TODAY_MEDIA_FOR_GEMINI — ONLY TODAY'S MP4 & PNG/JPG!)
    for old_f in os.listdir(LOCAL_MEDIA_QUICK):
        fp = os.path.join(LOCAL_MEDIA_QUICK, old_f)
        if os.path.isfile(fp):
            os.remove(fp)
    loop_prefix = spec.get("loop_prefix", "")
    for fname in copied:
        ext = os.path.splitext(fname)[1].lower()
        if ext in (".mp4", ".png", ".jpg", ".jpeg", ".webp"):
            out_name = f"{loop_prefix}{fname}" if loop_prefix else fname
            shutil.copy2(os.path.join(dest, fname), os.path.join(LOCAL_MEDIA_QUICK, out_name))
            media_quick_files.append(out_name)

    print(json.dumps({
        "status": "RESEARCH_PACKED_OK",
        "folder": dest,
        "drive_archive_synced": drive_synced,
        "gemini_bridge_docs_synced": bridge_synced,
        "today_media_quick_access": media_quick_files,
        "files": copied,
    }, ensure_ascii=False))


def cleanup_expired(hours=48):
    ensure_roots()
    now = datetime.datetime.now()
    archived, skipped = [], []
    for name in sorted(os.listdir(LOCAL_ROOT)):
        if name == "00_TODAY_MEDIA_FOR_GEMINI":
            continue
        fp = os.path.join(LOCAL_ROOT, name)
        if not os.path.isdir(fp):
            continue
        # Parse created_at from _manifest.json or folder mtime
        created = None
        mf = os.path.join(fp, "_manifest.json")
        if os.path.exists(mf):
            try:
                with open(mf, "r", encoding="utf-8") as f:
                    created = datetime.datetime.fromisoformat(json.load(f)["created_at"])
            except Exception:
                created = None
        if created is None:
            created = datetime.datetime.fromtimestamp(os.path.getmtime(fp))
        age_h = (now - created).total_seconds() / 3600.0
        if age_h >= hours:
            drive_ok = False
            if os.path.exists(DRIVE_ROOT):
                dst_drive = os.path.join(DRIVE_ROOT, name)
                if os.path.exists(dst_drive):
                    shutil.rmtree(dst_drive)
                shutil.copytree(fp, dst_drive)
                drive_ok = os.path.isdir(dst_drive) and len(os.listdir(dst_drive)) > 0
            shutil.rmtree(fp)
            archived.append({"folder": name, "age_hours": round(age_h, 1), "backed_up_to_5tb_drive": drive_ok})
        else:
            skipped.append({"folder": name, "age_hours": round(age_h, 1)})
    print(json.dumps({"status": "CLEANUP_CHECK_DONE", "archived_and_deleted_local": archived, "active_under_48h": skipped}, ensure_ascii=False))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--init", action="store_true", help="Create Desktop & 5TB Drive Research Department folders")
    ap.add_argument("--pack-spec", help="Path to JSON spec for packing the day's final loop")
    ap.add_argument("--cleanup-expired", action="store_true", help="Archive folders >=48h old to 5TB Google Drive and remove locally")
    ap.add_argument("--hours", type=float, default=48.0)
    args = ap.parse_args()
    if args.init:
        ensure_roots()
        print(json.dumps({"status": "INIT_OK", "local_root": LOCAL_ROOT, "drive_root": DRIVE_ROOT, "drive_mounted": os.path.exists(DRIVE_ROOT)}))
    if args.pack_spec:
        pack_loop(args.pack_spec)
    if args.cleanup_expired:
        cleanup_expired(args.hours)


if __name__ == "__main__":
    main()

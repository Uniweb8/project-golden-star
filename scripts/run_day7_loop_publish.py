"""
BharatLens HQ — Day 7 Automated 5-Platform Publisher & Step 14 Sync Runner
Publishes a Gate-3 APPROVED Day 7 Loop cleanly across:
  1. Website (bharatlenshq.com): 2 English Deep-Dive Articles + ₹19 PDF + ₹29 4-File Research Kit ZIP
  2. YouTube (@BharatLens_HQ): Category 27, 0 < or > chars (Loop 1 = PUBLIC LIVE; Loops 2-5 = Spaced Schedule)
  3. Facebook (Bharat Lens): Native Scheduled Reel (0 external URLs in caption, Meta Rescue spacing)
  4. Instagram (@bharatlens_hq): Local Task Scheduler Reel-Only (0 duplicate photo, Meta Rescue spacing)
  5. X (@BharatLens_HQ via Buffer Free): 2-Tweet Vault Thread (0 hashtags, 0 URL in Tweet 1 + Infographic)
  6. Step 14 Research Dept & Gemini Bridge Sync (exact pack_spec schema)
"""
import argparse, datetime, json, os, subprocess, sys

PROJ = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
SCRIPTS = os.path.join(PROJ, "scripts")
PY = sys.executable


def run_step(label, cmd):
    print(f"\n=== [{label}] ===", flush=True)
    r = subprocess.run(cmd, cwd=PROJ, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stdout[-1200:] if r.stdout else "", flush=True)
    if r.returncode != 0:
        print(f"[ERR {label}] rc={r.returncode}\n{r.stderr[-800:]}", flush=True)
    return r.returncode, r.stdout, r.stderr


def publish_loop(cfg_path):
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    os.makedirs(cfg["work_dir"], exist_ok=True)
    results = {}

    # 1. Website + Store (2 Articles + ₹19 PDF + ₹29 4-File Kit)
    rc, out, err = run_step("WEBSITE+STORE", [
        PY, os.path.join(SCRIPTS, "website_publish_helper.py"),
        "--articles-json", cfg["articles_json"],
        "--product-json", cfg["products_json"],
    ])
    results["website"] = {"rc": rc, "out": out[-400:]}

    # 2. YouTube Upload
    yt_desc_file = os.path.join(cfg["work_dir"], "yt_desc.txt")
    clean_desc = cfg["yt_desc"].replace("<", "under ").replace(">", "over ")
    open(yt_desc_file, "w", encoding="utf-8").write(clean_desc)
    yt_cmd = [
        PY, os.path.join(SCRIPTS, "youtube_auto_upload.py"),
        "--file", cfg["yt_mp4"],
        "--title", cfg["yt_title"],
        "--desc-file", yt_desc_file,
        "--tags", cfg["yt_tags"],
        "--category", "27",
        "--lang", "hi",
    ]
    if cfg.get("yt_publish_at"):
        yt_cmd += ["--publish-at", cfg["yt_publish_at"]]
    else:
        yt_cmd += ["--privacy", cfg.get("yt_privacy", "public")]
    rc, out, err = run_step("YOUTUBE", yt_cmd)
    vid_id = ""
    try:
        j = json.loads(out[out.find("{"):])
        vid_id = j.get("video_id", "")
    except Exception:
        pass
    results["youtube"] = {"rc": rc, "video_id": vid_id, "out": out[-400:]}

    # 3. Facebook Scheduled Reel (0 URLs in caption!)
    fb_cap_file = os.path.join(cfg["work_dir"], "fb_cap.txt")
    open(fb_cap_file, "w", encoding="utf-8").write(cfg["fb_caption"])
    fb_unix = int(datetime.datetime.fromisoformat(cfg["fb_schedule_iso"]).timestamp())
    rc, out, err = run_step("FACEBOOK", [
        PY, os.path.join(SCRIPTS, "meta_auto_upload.py"),
        "--fb-reel", cfg["fb_mp4"],
        "--caption-file", fb_cap_file,
        "--fb-schedule-unix", str(fb_unix),
    ])
    results["facebook"] = {"rc": rc, "out": out[-400:]}

    # 4. Instagram Scheduled Reel-Only (Windows Task Scheduler)
    ig_cap_file = os.path.join(cfg["work_dir"], "ig_cap.txt")
    open(ig_cap_file, "w", encoding="utf-8").write(cfg["ig_caption"])
    rc, out, err = run_step("INSTAGRAM", [
        PY, os.path.join(SCRIPTS, "schedule_ig_local.py"),
        "--job-id", cfg["ig_job_id"],
        "--run-at", cfg["ig_run_at"],
        "--reel-file", cfg["ig_mp4"],
        "--caption-file", ig_cap_file,
    ])
    results["instagram"] = {"rc": rc, "out": out[-400:]}

    # 5. X Thread via Buffer Free (with automatic Local Task Scheduler fallback if 10/10 Buffer Free slots full!)
    x_json_file = os.path.join(cfg["work_dir"], "x_thread.json")
    open(x_json_file, "w", encoding="utf-8").write(json.dumps(cfg["x_thread"], ensure_ascii=False, indent=2))
    rc, out, err = run_step("BUFFER_X", [
        PY, os.path.join(SCRIPTS, "buffer_x_auto.py"),
        "--thread-json", x_json_file,
        "--mode", "customScheduled",
        "--due-at", cfg["x_due_at"],
    ])
    if "LimitReachedError" in (out or ""):
        x_job = f"BharatLens_X_{cfg['loop_prefix']}"
        rc, out, err = run_step("X_LOCAL_FALLBACK", [
            PY, os.path.join(SCRIPTS, "schedule_x_local.py"),
            "--job-id", x_job,
            "--run-at", cfg["x_due_at"][:19],
            "--thread-json", x_json_file,
        ])
    results["x_buffer"] = {"rc": rc, "out": out[-400:]}

    # 6. Step 14 Research Dept + Gemini Bridge Sync
    brief_md = os.path.join(cfg["work_dir"], "daily_brief.md")
    open(brief_md, "w", encoding="utf-8").write(
        f"# BharatLens HQ — {cfg['day_loop']} Brief ({cfg['date']})\n\n"
        f"- **Title:** {cfg['yt_title']}\n"
        f"- **YouTube ID:** `{vid_id}` ({cfg.get('yt_publish_at') or 'PUBLIC LIVE'})\n"
        f"- **Facebook Schedule:** {cfg['fb_schedule_iso']}\n"
        f"- **Instagram Job:** `{cfg['ig_job_id']}` ({cfg['ig_run_at']})\n"
        f"- **X Buffer Schedule:** {cfg['x_due_at']}\n"
        f"- **Website & Store:** 2 Deep-Dive Articles + ₹19 PDF + ₹29 4-File Research Kit ZIP\n"
    )
    pack_spec = {
        "folder_name": cfg["folder_name"],
        "loop_prefix": cfg["loop_prefix"],
        "date": cfg["date"],
        "day_loop": cfg["day_loop"],
        "title": cfg["yt_title"],
        "yt_video": cfg["yt_mp4"],
        "ig_video": cfg["ig_mp4"],
        "fb_video": cfg["fb_mp4"],
        "infographic": cfg["infographic_png"],
        "store_pdf": cfg["pdf_web_path"],
        "daily_brief": brief_md,
        "changed_scripts": [
            os.path.join(SCRIPTS, "studio_v5.py"),
            os.path.join(SCRIPTS, "build_d7_loop_assets.py"),
            os.path.join(SCRIPTS, "build_research_kit.py"),
        ],
        "links": [
            {"platform": "YouTube", "label": cfg["yt_title"], "url": f"https://youtube.com/shorts/{vid_id}" if vid_id else "https://www.youtube.com/@BharatLens_HQ"},
            {"platform": "Website", "label": "Live Tracker & Articles", "url": f"https://bharatlenshq.com/articles/{cfg['art1_slug']}/"},
            {"platform": "Store Kit", "label": "4-File Research Kit + PDF", "url": "https://bharatlenshq.com/#store"},
            {"platform": "Instagram", "label": cfg["ig_job_id"], "url": "https://www.instagram.com/bharatlens_hq/"},
            {"platform": "Facebook", "label": "Scheduled Reel", "url": "https://www.facebook.com/profile.php?id=61598009308530"},
            {"platform": "X", "label": "Buffer Scheduled Thread", "url": "https://x.com/BharatLens_HQ"},
        ],
        "screenshots": [
            {"caption": f"{cfg['loop_prefix']} Gate-0 Contact Sheet", "path": cfg["gate0_jpg"]},
            {"caption": f"{cfg['loop_prefix']} 4x5 Viral Newsroom Infographic", "path": cfg["infographic_png"]},
        ],
        "yt_title": cfg["yt_title"],
        "yt_tags": cfg["yt_tags"],
        "script": cfg["script_text"],
    }
    ps_path = os.path.join(cfg["work_dir"], "pack_spec.json")
    open(ps_path, "w", encoding="utf-8").write(json.dumps(pack_spec, ensure_ascii=False, indent=2))
    rc, out, err = run_step("STEP14_SYNC", [
        PY, os.path.join(SCRIPTS, "research_dept_helper.py"), "--pack-spec", ps_path
    ])
    results["step14_sync"] = {"rc": rc, "out": out[-300:]}

    res_out = os.path.join(cfg["work_dir"], "publish_results.json")
    open(res_out, "w", encoding="utf-8").write(json.dumps(results, ensure_ascii=False, indent=2))
    print("\nALL_5_PLATFORMS_SUMMARY:", json.dumps({k: v["rc"] for k, v in results.items()}), "YT_ID:", vid_id, flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    publish_loop(ap.parse_args().config)

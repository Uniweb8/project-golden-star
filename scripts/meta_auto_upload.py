"""
Project Golden Star — 100% Free Official Meta Graph API Auto-Uploader (Facebook Page + Instagram Creator)
- Credentials stored strictly in `.secrets/meta_config.json` (gitignored, NEVER committed to GitHub!)
- Required keys in `.secrets/meta_config.json`:
    {
      "page_id": "<FACEBOOK_PAGE_ID>",
      "ig_user_id": "<INSTAGRAM_BUSINESS_ACCOUNT_ID>",
      "page_access_token": "<LONG_LIVED_PAGE_ACCESS_TOKEN>"
    }
- Usage:
    python scripts/meta_auto_upload.py --verify
    python scripts/meta_auto_upload.py --fb-reel "video.mp4" --caption-file "cap.txt"
    python scripts/meta_auto_upload.py --fb-photo "img.png" --caption-file "cap.txt"
    python scripts/meta_auto_upload.py --ig-reel-url "https://..." --caption-file "cap.txt"
    python scripts/meta_auto_upload.py --ig-photo-url "https://..." --caption-file "cap.txt"
"""
import argparse
import json
import os
import re
import time
import requests

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
CFG_PATH = os.path.join(BASE, ".secrets", "meta_config.json")
GRAPH = "https://graph.facebook.com/v21.0"


def load_cfg():
    if not os.path.exists(CFG_PATH):
        raise FileNotFoundError(f"Missing {CFG_PATH}. Complete Meta Developer token setup first.")
    with open(CFG_PATH, "r", encoding="utf-8-sig") as f:
        return json.load(f)


def verify(cfg):
    r_fb = requests.get(
        f"{GRAPH}/{cfg['page_id']}",
        params={"fields": "id,name,instagram_business_account", "access_token": cfg["page_access_token"]},
        timeout=30,
    ).json()
    ig_id = cfg.get("ig_user_id") or r_fb.get("instagram_business_account", {}).get("id")
    r_ig = {}
    if ig_id:
        r_ig = requests.get(
            f"{GRAPH}/{ig_id}",
            params={"fields": "id,username,followers_count,media_count", "access_token": cfg["page_access_token"]},
            timeout=30,
        ).json()
    print(json.dumps({"status": "META_API_VERIFIED", "facebook_page": r_fb, "instagram": r_ig}, ensure_ascii=False, indent=2))


def strip_urls_for_fb_reel(caption: str):
    """P0 Audit Directive #01: Strip ALL external http/https URLs from Facebook Reel main caption
    so Meta Reels algorithm never suppresses reach to 0 views. Returns (clean_caption, extracted_urls)."""
    urls = re.findall(r"https?://\S+", caption or "")
    cleaned = re.sub(r"https?://\S+", "", caption or "")
    cleaned = re.sub(r"[ \t]+(\n)", r"\1", cleaned)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned).strip()
    return cleaned, urls


def upload_fb_reel(cfg, video_path: str, caption: str, schedule_unix: int = None, first_comment: str = None):
    token = cfg["page_access_token"]
    page_id = cfg["page_id"]
    fsize = os.path.getsize(video_path)
    clean_cap, stripped_urls = strip_urls_for_fb_reel(caption)

    # 1. Start upload session
    init = requests.post(
        f"{GRAPH}/{page_id}/video_reels",
        data={"upload_phase": "start", "access_token": token},
        timeout=30,
    ).json()
    vid_id = init["video_id"]
    upload_url = init["upload_url"]

    # 2. Binary upload
    with open(video_path, "rb") as f:
        up = requests.post(
            upload_url,
            headers={
                "Authorization": f"OAuth {token}",
                "offset": "0",
                "file_size": str(fsize),
            },
            data=f.read(),
            timeout=300,
        ).json()

    # 3. Finish & publish (or schedule natively 10m–30d ahead — 0 external URLs in main caption!)
    fin_data = {
        "access_token": token,
        "video_id": vid_id,
        "upload_phase": "finish",
        "video_state": "SCHEDULED" if schedule_unix else "PUBLISHED",
        "description": clean_cap,
    }
    if schedule_unix:
        fin_data["scheduled_publish_time"] = str(int(schedule_unix))
    fin = requests.post(
        f"{GRAPH}/{page_id}/video_reels",
        data=fin_data,
        timeout=60,
    ).json()

    # 4. If published live & URL/comment exists, post link strictly as First Comment!
    comment_res = None
    comment_text = first_comment or (f"📖 पूरा डेटा रिपोर्ट और Analysis Report PDF: {stripped_urls[0]}" if stripped_urls else None)
    if not schedule_unix and comment_text and fin.get("post_id"):
        try:
            comment_res = requests.post(
                f"{GRAPH}/{fin['post_id']}/comments",
                data={"message": comment_text, "access_token": token},
                timeout=30,
            ).json()
        except Exception as e:
            comment_res = {"error": str(e)}

    status_lbl = "FB_REEL_SCHEDULED" if schedule_unix else "FB_REEL_PUBLISHED"
    print(json.dumps({
        "status": status_lbl,
        "video_id": vid_id,
        "scheduled_publish_time": schedule_unix,
        "stripped_urls_from_main_caption": stripped_urls,
        "first_comment": comment_res,
        "upload": up,
        "finish": fin,
    }, ensure_ascii=False, indent=2))


def upload_fb_photo(cfg, image_path: str, caption: str, schedule_unix: int = None):
    data = {"caption": caption, "published": "false" if schedule_unix else "true", "access_token": cfg["page_access_token"]}
    if schedule_unix:
        data["scheduled_publish_time"] = str(int(schedule_unix))
    with open(image_path, "rb") as f:
        res = requests.post(
            f"{GRAPH}/{cfg['page_id']}/photos",
            data=data,
            files={"source": f},
            timeout=60,
        ).json()
    status_lbl = "FB_PHOTO_SCHEDULED" if schedule_unix else "FB_PHOTO_PUBLISHED"
    print(json.dumps({"status": status_lbl, "scheduled_publish_time": schedule_unix, "response": res}, ensure_ascii=False, indent=2))


def upload_ig_media(cfg, media_type: str, media_url: str, caption: str, cover_url: str = None):
    token = cfg["page_access_token"]
    ig_id = cfg["ig_user_id"]
    payload = {"caption": caption, "access_token": token}
    if media_type == "REELS":
        payload["media_type"] = "REELS"
        payload["video_url"] = media_url
        if cover_url:
            payload["cover_url"] = cover_url
    else:
        payload["image_url"] = media_url

    c = requests.post(f"{GRAPH}/{ig_id}/media", data=payload, timeout=60).json()
    cid = c["id"]

    # Poll until FINISHED (max 90s)
    for _ in range(18):
        st = requests.get(f"{GRAPH}/{cid}", params={"fields": "status_code", "access_token": token}, timeout=30).json()
        if st.get("status_code") in ("FINISHED", "PUBLISHED"):
            break
        if st.get("status_code") == "ERROR":
            raise RuntimeError(f"IG container failed: {st}")
        time.sleep(5)

    pub = requests.post(
        f"{GRAPH}/{ig_id}/media_publish",
        data={"creation_id": cid, "access_token": token},
        timeout=60,
    ).json()
    print(json.dumps({"status": f"IG_{media_type}_PUBLISHED", "container": c, "publish": pub}, ensure_ascii=False, indent=2))


def upload_ig_reel_file(cfg, video_path: str, caption: str):
    """Upload Instagram Native Reel directly from local MP4 via Meta official resumable rupload (zero 3rd-party host!)."""
    token = cfg["page_access_token"]
    ig_id = cfg["ig_user_id"]
    fsize = os.path.getsize(video_path)

    # 1. Create resumable container
    c = requests.post(
        f"{GRAPH}/{ig_id}/media",
        data={
            "media_type": "REELS",
            "upload_type": "resumable",
            "caption": caption,
            "access_token": token,
        },
        timeout=60,
    ).json()
    if "id" not in c:
        raise RuntimeError(f"IG resumable init failed: {c}")
    cid = c["id"]
    up_url = c.get("uri") or f"https://rupload.facebook.com/ig-api-upload/v21.0/{cid}"

    # 2. Binary upload
    with open(video_path, "rb") as f:
        up = requests.post(
            up_url,
            headers={
                "Authorization": f"OAuth {token}",
                "offset": "0",
                "file_size": str(fsize),
            },
            data=f.read(),
            timeout=300,
        ).json()

    # 3. Poll until FINISHED (max 120s)
    for _ in range(24):
        st = requests.get(f"{GRAPH}/{cid}", params={"fields": "status_code", "access_token": token}, timeout=30).json()
        if st.get("status_code") in ("FINISHED", "PUBLISHED"):
            break
        if st.get("status_code") == "ERROR":
            raise RuntimeError(f"IG container failed: {st}")
        time.sleep(5)

    pub = requests.post(
        f"{GRAPH}/{ig_id}/media_publish",
        data={"creation_id": cid, "access_token": token},
        timeout=60,
    ).json()
    print(json.dumps({"status": "IG_REEL_PUBLISHED", "container": c, "upload": up, "publish": pub}, ensure_ascii=False, indent=2))


def main():
    p = argparse.ArgumentParser(description="Bharat Lens Official Meta Graph API Auto-Uploader")
    p.add_argument("--verify", action="store_true")
    p.add_argument("--fb-reel")
    p.add_argument("--fb-photo")
    p.add_argument("--fb-schedule-unix", type=int, default=None, help="Optional Unix timestamp (10m-30d ahead) for native FB scheduling")
    p.add_argument("--ig-reel-file")
    p.add_argument("--ig-reel-url")
    p.add_argument("--ig-cover-url")
    p.add_argument("--ig-photo-url")
    p.add_argument("--caption", default="")
    p.add_argument("--caption-file")
    args = p.parse_args()

    cfg = load_cfg()
    if args.verify:
        verify(cfg)
        return

    cap = args.caption
    if args.caption_file:
        with open(args.caption_file, "r", encoding="utf-8") as f:
            cap = f.read().strip()

    if args.fb_reel:
        upload_fb_reel(cfg, args.fb_reel, cap, args.fb_schedule_unix)
    if args.fb_photo:
        upload_fb_photo(cfg, args.fb_photo, cap, args.fb_schedule_unix)
    if args.ig_reel_file:
        upload_ig_reel_file(cfg, args.ig_reel_file, cap)
    if args.ig_reel_url:
        upload_ig_media(cfg, "REELS", args.ig_reel_url, cap, args.ig_cover_url)
    if args.ig_photo_url:
        upload_ig_media(cfg, "PHOTO", args.ig_photo_url, cap)


if __name__ == "__main__":
    main()

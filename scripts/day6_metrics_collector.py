import json, os, requests, shutil
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

PROJ = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
WEB = r"C:\Users\HP\.gemini\antigravity\scratch\BharatLens-Web"
out = {}

# 1. YouTube Live Metrics
try:
    creds = Credentials.from_authorized_user_file(os.path.join(PROJ, ".secrets", "youtube_token.json"))
    if creds.expired and creds.refresh_token:
        creds.refresh(Request())
    yt = build("youtube", "v3", credentials=creds)
    ch = yt.channels().list(part="snippet,statistics,contentDetails", mine=True).execute()["items"][0]
    out["youtube_channel"] = {
        "title": ch["snippet"]["title"],
        "subscribers": int(ch["statistics"].get("subscriberCount", 0)),
        "total_views": int(ch["statistics"].get("viewCount", 0)),
        "video_count": int(ch["statistics"].get("videoCount", 0)),
    }
    pl_id = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    pl = yt.playlistItems().list(part="contentDetails", playlistId=pl_id, maxResults=15).execute()
    vids = [it["contentDetails"]["videoId"] for it in pl.get("items", [])]
    if vids:
        vs = yt.videos().list(part="snippet,statistics,status", id=",".join(vids)).execute()["items"]
        out["youtube_recent"] = [
            {
                "id": v["id"],
                "title": v["snippet"]["title"][:52],
                "status": v["status"].get("privacyStatus"),
                "publishAt": v["status"].get("publishAt", v["snippet"].get("publishedAt")),
                "views": int(v["statistics"].get("viewCount", 0)),
                "likes": int(v["statistics"].get("likeCount", 0)),
                "comments": int(v["statistics"].get("commentCount", 0)),
            }
            for v in vs
        ]
except Exception as e:
    out["youtube_error"] = str(e)

# 2. Meta (FB + IG) Live Metrics
try:
    mcfg = json.load(open(os.path.join(PROJ, ".secrets", "meta_config.json"), encoding="utf-8-sig"))
    fb = requests.get(
        f"https://graph.facebook.com/v21.0/{mcfg['page_id']}",
        params={"fields": "name,followers_count,fan_count", "access_token": mcfg["page_access_token"]},
        timeout=20,
    ).json()
    ig = requests.get(
        f"https://graph.facebook.com/v21.0/{mcfg['ig_user_id']}",
        params={"fields": "username,followers_count,media_count", "access_token": mcfg["page_access_token"]},
        timeout=20,
    ).json()
    out["facebook"] = fb
    out["instagram"] = ig
except Exception as e:
    out["meta_error"] = str(e)

# 3. Website Stats
try:
    arts = json.load(open(os.path.join(WEB, "data", "articles.json"), encoding="utf-8"))
    store = json.load(open(os.path.join(WEB, "data", "store_catalog.json"), encoding="utf-8"))
    out["website"] = {"articles": len(arts), "store_pdfs": len(store)}
except Exception as e:
    out["website_error"] = str(e)

# 4. Bridge Orders + Quick Media + Disk
orders_dir = r"G:\My Drive\BharatLens_Gemini_Bridge\02_From_Gemini_Orders"
out["gemini_orders"] = sorted(os.listdir(orders_dir)) if os.path.exists(orders_dir) else "NOT_MOUNTED"
bridge_dir = r"G:\My Drive\BharatLens_Gemini_Bridge\01_To_Gemini_Daily"
out["bridge_01_files"] = sorted(os.listdir(bridge_dir)) if os.path.exists(bridge_dir) else "NOT_MOUNTED"
quick_dir = r"C:\Users\HP\Desktop\Research_Department\00_TODAY_MEDIA_FOR_GEMINI"
out["quick_media_files"] = sorted(os.listdir(quick_dir)) if os.path.exists(quick_dir) else "MISSING"
total, used, free = shutil.disk_usage("C:\\")
out["c_free_gb"] = round(free / (1024**3), 2)

# 5. Check IG Scheduled Queue Logs (did D4L2/D4L3 fire on 26 Dec?)
q_root = os.path.join(PROJ, "workspace", "06_scheduled_queue")
ig_logs = {}
if os.path.exists(q_root):
    for job in sorted(os.listdir(q_root)):
        lp = os.path.join(q_root, job, "publish_log.txt")
        if os.path.exists(lp):
            ig_logs[job] = open(lp, encoding="utf-8", errors="ignore").read()[-250:]
        else:
            ig_logs[job] = "PENDING_NOT_TRIGGERED_YET"
out["ig_queue_logs"] = ig_logs

print(json.dumps(out, ensure_ascii=False, indent=2))

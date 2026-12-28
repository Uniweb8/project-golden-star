"""
Project Golden Star — 100% Free Official YouTube Data API v3 Auto-Uploader
- Uses official Google OAuth2 Desktop flow (1-time user approval, zero monthly cost, 10,000 free units/day = up to 6 uploads/day)
- Credentials & token are stored strictly inside `.secrets/` (gitignored, NEVER committed to GitHub!)
- Usage:
    1) First-time OAuth authorization:
       python scripts/youtube_auto_upload.py --auth-only
    2) Unattended video upload:
       python scripts/youtube_auto_upload.py --file "path/to/video.mp4" --title "..." --desc-file "desc.txt" --tags "tag1,tag2" --privacy unlisted
"""
import argparse
import json
import os
import sys
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
SECRETS_DIR = os.path.join(BASE, ".secrets")
CLIENT_SECRET = os.path.join(SECRETS_DIR, "client_secret.json")
TOKEN_FILE = os.path.join(SECRETS_DIR, "youtube_token.json")

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly",
]


def get_service():
    os.makedirs(SECRETS_DIR, exist_ok=True)
    if not os.path.exists(CLIENT_SECRET):
        raise FileNotFoundError(
            f"Missing OAuth client secret at: {CLIENT_SECRET}\n"
            "Download the Desktop OAuth Client JSON from Google Cloud Console and save it there."
        )

    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET, SCOPES)
            creds = flow.run_local_server(port=0, prompt="consent")
        with open(TOKEN_FILE, "w", encoding="utf-8") as f:
            f.write(creds.to_json())

    return build("youtube", "v3", credentials=creds)


def main():
    parser = argparse.ArgumentParser(description="Bharat Lens Official YouTube Auto-Uploader")
    parser.add_argument("--auth-only", action="store_true", help="Run 1-time OAuth login & verify Bharat Lens channel")
    parser.add_argument("--file", help="Path to MP4 video file")
    parser.add_argument("--title", help="Video title (<= 100 chars)")
    parser.add_argument("--desc", default="", help="Video description text")
    parser.add_argument("--desc-file", help="Path to UTF-8 text file containing description")
    parser.add_argument("--tags", default="", help="Comma-separated tags")
    parser.add_argument("--category", default="27", help="YouTube categoryId (27 = Education, 28 = Science & Tech)")
    parser.add_argument("--lang", default="hi", help="Default audio/video language (hi = Hindi)")
    parser.add_argument("--privacy", default="unlisted", choices=["public", "unlisted", "private"])
    parser.add_argument("--publish-at", default="", help="Optional ISO-8601 schedule time (e.g. 2026-12-25T20:30:00+05:30); forces privacy=private")
    parser.add_argument("--thumbnail", default="", help="Optional path to custom 1280x720 thumbnail JPG/PNG")
    args = parser.parse_args()

    yt = get_service()

    if args.auth_only:
        resp = yt.channels().list(part="snippet,statistics", mine=True).execute()
        items = resp.get("items", [])
        if not items:
            print("AUTHORIZED, but no YouTube channel returned for this Google account.")
            return
        ch = items[0]
        print(json.dumps({
            "status": "AUTH_VERIFIED",
            "channel_id": ch["id"],
            "title": ch["snippet"]["title"],
            "customUrl": ch["snippet"].get("customUrl"),
            "videoCount": ch["statistics"].get("videoCount"),
        }, ensure_ascii=False, indent=2))
        return

    if not args.file or not os.path.exists(args.file):
        raise FileNotFoundError(f"Video file not found: {args.file}")
    if not args.title:
        raise ValueError("--title is required for upload")

    desc = args.desc
    if args.desc_file:
        with open(args.desc_file, "r", encoding="utf-8") as f:
            desc = f.read().strip()

    tags = [t.strip() for t in args.tags.split(",") if t.strip()]

    status_obj = {
        "privacyStatus": "private" if args.publish_at else args.privacy,
        "selfDeclaredMadeForKids": False,
    }
    if args.publish_at:
        status_obj["publishAt"] = args.publish_at

    body = {
        "snippet": {
            "title": args.title[:100],
            "description": desc,
            "tags": tags,
            "categoryId": str(args.category),
            "defaultLanguage": args.lang,
            "defaultAudioLanguage": args.lang,
        },
        "status": status_obj,
    }

    media = MediaFileUpload(args.file, mimetype="video/mp4", chunksize=4 * 1024 * 1024, resumable=True)
    req = yt.videos().insert(part="snippet,status", body=body, media_body=media)

    print(f"Uploading {os.path.basename(args.file)} via YouTube Data API v3...")
    response = None
    while response is None:
        status, response = req.next_chunk()
        if status:
            print(f"Progress: {int(status.progress() * 100)}%")

    vid_id = response["id"]
    thumb_status = "NONE"
    if args.thumbnail and os.path.exists(args.thumbnail):
        try:
            mime = "image/png" if args.thumbnail.lower().endswith(".png") else "image/jpeg"
            yt.thumbnails().set(videoId=vid_id, media_body=MediaFileUpload(args.thumbnail, mimetype=mime)).execute()
            thumb_status = "SET_OK"
        except Exception as te:
            thumb_status = f"THUMB_WARN: {te}"
    print(json.dumps({
        "status": "UPLOADED",
        "video_id": vid_id,
        "thumbnail": thumb_status,
        "studio_edit_url": f"https://studio.youtube.com/video/{vid_id}/edit",
        "watch_url": f"https://www.youtube.com/watch?v={vid_id}",
        "shorts_url": f"https://youtube.com/shorts/{vid_id}",
        "privacyStatus": response.get("status", {}).get("privacyStatus"),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

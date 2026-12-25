"""
Update all 8 published Bharat Lens YouTube Shorts descriptions via YouTube Data API v3
to cross-link exact Deep-Dive Articles, BharatLens HQ Store (Study Notes PDF),
all 5 Combined Platforms, and official departmental email (Zero Master Gmail Leak — Art. 31).
"""
import os
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

os.chdir(r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star")

VIDEO_ARTICLE_MAP = {
    "3YkeQ0_1Un4": ("brahmos-2-mach-8-hypersonic-missile", "BrahMos-2 Mach 8 Study Notes PDF"),
    "oUHSr-BKxl4": ("india-amca-5th-gen-stealth-fighter", "AMCA 5th-Gen Stealth Study Notes PDF"),
    "NYsPK221UW8": ("gaganyaan-4-indian-astronauts-8g-training", "ISRO Gaganyaan Complete 4-Part Dossier PDF"),
    "IryX5udofSU": ("gaganyaan-1600c-reentry-heat-shield-parachutes", "ISRO Gaganyaan Complete 4-Part Dossier PDF"),
    "yg7s1doj_r0": ("isro-vyommitra-half-humanoid-robot-g1", "ISRO Gaganyaan Complete 4-Part Dossier PDF"),
    "zZ1JhvbhHEw": ("isro-gaganyaan-8000-tests-roadmap", "ISRO Gaganyaan Complete 4-Part Dossier PDF"),
    "MGvafyiwGKo": ("india-mega-trade-deals-hat-trick-eu-uk-efta", "India Mega Trade Deals Study Notes PDF"),
    "sPNyn3hlIEE": ("india-9th-unsc-non-permanent-bid-reforms", "India 9th UNSC Bid Study Notes PDF"),
}

creds = Credentials.from_authorized_user_file(".secrets/youtube_token.json")
if creds.expired and creds.refresh_token:
    creds.refresh(Request())
    with open(".secrets/youtube_token.json", "w") as f:
        f.write(creds.to_json())

yt = build("youtube", "v3", credentials=creds)
resp = yt.videos().list(part="snippet", id=",".join(VIDEO_ARTICLE_MAP.keys())).execute()

MARKER = "━━━ BHARATLENS HQ OFFICIAL LINKS ━━━"
updated = 0
for item in resp.get("items", []):
    vid = item["id"]
    sn = item["snippet"]
    art_id, note_title = VIDEO_ARTICLE_MAP[vid]
    desc = sn.get("description", "")
    # Remove any older marker block cleanly so script is 100% idempotent
    if MARKER in desc:
        desc = desc.split(MARKER)[0].rstrip()

    block = (
        f"\n\n{MARKER}\n"
        f"📖 Read Full Deep-Dive Report: https://bharatlenshq.com/#article/{art_id}\n"
        f"🛒 Download {note_title} (BharatLens HQ Store): https://bharatlenshq.com/#store\n"
        f"⭐ Join BharatLens HQ Membership: https://bharatlenshq.com/#membership\n"
        f"🌐 Official Website: https://bharatlenshq.com\n\n"
        f"🔗 Follow BharatLens HQ Everywhere:\n"
        f"• X (Twitter): https://x.com/BharatLens_HQ\n"
        f"• Instagram: https://www.instagram.com/bharatlens_hq/\n"
        f"• Facebook: https://www.facebook.com/profile.php?id=61598009308530\n\n"
        f"📩 Business & Partnerships: partnerships@bharatlenshq.com | Reader Desk: contact@bharatlenshq.com\n"
        f"© 2026 BharatLens HQ (bharatlenshq.com). All Rights Reserved."
    )
    new_desc = (desc + block).strip()
    if len(new_desc) > 4950:
        new_desc = new_desc[:4950]

    body = {
        "id": vid,
        "snippet": {
            "title": sn["title"],
            "description": new_desc,
            "categoryId": sn.get("categoryId", "27"),
            "tags": sn.get("tags", []),
            "defaultLanguage": sn.get("defaultLanguage", "hi"),
        },
    }
    yt.videos().update(part="snippet", body=body).execute()
    updated += 1
    print(f"UPDATED_YT_DESC [{updated}/8]: {vid} -> https://bharatlenshq.com/#article/{art_id}")

print(f"ALL_YT_DESCRIPTIONS_UPDATED: {updated}/8")

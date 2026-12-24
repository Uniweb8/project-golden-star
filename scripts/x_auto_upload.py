"""
Project Golden Star — 100% Free Official X (Twitter) API v2 Auto-Publisher
- Uses OAuth 1.0a User Context (Free Tier = up to 500 posts/month, ₹0 cost, ZERO browser upload prompts!)
- Credentials stored strictly in `.secrets/x_config.json` (gitignored, NEVER committed to GitHub!):
    {
      "api_key": "...",
      "api_secret": "...",
      "access_token": "...",
      "access_token_secret": "..."
    }
- Usage:
    python scripts/x_auto_upload.py --verify
    python scripts/x_auto_upload.py --thread-json "path/to/thread.json"
      where thread.json is: [{"text": "Tweet 1...", "image": "path/to/card1.png"}, {"text": "Tweet 2..."}, ...]
"""
import argparse
import json
import os
import tweepy

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
CFG_PATH = os.path.join(BASE, ".secrets", "x_config.json")


def load_clients():
    if not os.path.exists(CFG_PATH):
        raise FileNotFoundError(f"Missing {CFG_PATH}. Complete X Developer Free Tier keys setup first.")
    with open(CFG_PATH, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    # v1.1 API for media upload (images), v2 Client for creating tweets & threads
    auth = tweepy.OAuth1UserHandler(
        cfg["api_key"], cfg["api_secret"],
        cfg["access_token"], cfg["access_token_secret"],
    )
    api_v1 = tweepy.API(auth)
    client_v2 = tweepy.Client(
        consumer_key=cfg["api_key"],
        consumer_secret=cfg["api_secret"],
        access_token=cfg["access_token"],
        access_token_secret=cfg["access_token_secret"],
    )
    return api_v1, client_v2


def main():
    p = argparse.ArgumentParser(description="Bharat Lens Official X API v2 Auto-Publisher")
    p.add_argument("--verify", action="store_true")
    p.add_argument("--thread-json", help="Path to JSON array of tweets [{text, image?}]")
    args = p.parse_args()

    api_v1, client_v2 = load_clients()

    if args.verify:
        me = client_v2.get_me()
        print(json.dumps({
            "status": "X_API_VERIFIED",
            "id": str(me.data.id),
            "name": me.data.name,
            "username": me.data.username,
        }, ensure_ascii=False, indent=2))
        return

    if not args.thread_json or not os.path.exists(args.thread_json):
        raise FileNotFoundError(f"Thread JSON not found: {args.thread_json}")

    with open(args.thread_json, "r", encoding="utf-8") as f:
        tweets = json.load(f)

    prev_id = None
    posted = []
    for idx, item in enumerate(tweets, start=1):
        media_ids = None
        if item.get("image") and os.path.exists(item["image"]):
            m = api_v1.media_upload(filename=item["image"])
            media_ids = [m.media_id_string]
        resp = client_v2.create_tweet(
            text=item["text"],
            media_ids=media_ids,
            in_reply_to_tweet_id=prev_id,
        )
        tid = str(resp.data["id"])
        prev_id = tid
        posted.append({"index": idx, "tweet_id": tid, "url": f"https://x.com/BharatLens_HQ/status/{tid}"})

    print(json.dumps({"status": "X_THREAD_PUBLISHED", "tweets": posted}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

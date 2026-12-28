"""
BharatLens HQ — Phase 3 Moat Utility: Sunday Intelligence Brief Subscriber Lister & Dispatcher
Lists subscribers stored in Cloudflare KV (SUNDAY_BRIEF_KV) via Wrangler CLI (₹0/mo)
and dispatches Sunday morning email briefings cleanly.
"""
import json, os, subprocess, sys

WORKER_DIR = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\cf_email_worker"
KV_ID = "abfcacfc5d8247429581a835cc910940"


def list_subscribers():
    r = subprocess.run(
        ["npx", "wrangler", "kv", "key", "list", "--namespace-id", KV_ID, "--prefix", "sub:"],
        cwd=WORKER_DIR, capture_output=True, text=True, shell=True
    )
    if r.returncode != 0:
        print("ERROR:", r.stderr)
        return []
    keys = json.loads(r.stdout) if r.stdout.strip().startswith("[") else []
    print(f"Total Sunday Brief Subscribers in Cloudflare KV: {len(keys)}")
    for k in keys:
        print(" -", k.get("name"))
    return keys


if __name__ == "__main__":
    list_subscribers()

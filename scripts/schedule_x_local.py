"""
BharatLens HQ — Zero-Cost Local X Scheduler Fallback (when Buffer Free 10-slot queue is full)
Stages the thread JSON + infographic in workspace/06_scheduled_queue/<job_id>/ and registers a
Windows Scheduled Task (-StartWhenAvailable) to publish via `buffer_x_auto.py --mode shareNow`.
"""
import argparse, datetime, json, os, shutil, subprocess, sys

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
QUEUE_ROOT = os.path.join(BASE, "workspace", "06_scheduled_queue")
BUF_PY = os.path.join(BASE, "scripts", "buffer_x_auto.py")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--job-id", required=True)
    ap.add_argument("--run-at", required=True, help="Local ISO e.g. 2027-01-02T12:30:00")
    ap.add_argument("--thread-json", required=True)
    args = ap.parse_args()

    job_dir = os.path.join(QUEUE_ROOT, args.job_id)
    os.makedirs(job_dir, exist_ok=True)
    tweets = json.load(open(args.thread_json, encoding="utf-8"))
    for tw in tweets:
        if tw.get("image") and os.path.exists(tw["image"]):
            dst_img = os.path.join(job_dir, os.path.basename(tw["image"]))
            shutil.copy2(tw["image"], dst_img)
            tw["image"] = dst_img
    staged_json = os.path.join(job_dir, "thread.json")
    open(staged_json, "w", encoding="utf-8").write(json.dumps(tweets, ensure_ascii=False, indent=2))

    runner_py = os.path.join(job_dir, "run_x.py")
    log_path = os.path.join(job_dir, "publish_log.txt")
    open(runner_py, "w", encoding="utf-8").write(
        f"import datetime, subprocess, sys\n"
        f"with open({log_path!r}, 'a', encoding='utf-8') as lf:\n"
        f"  lf.write('=== TRIGGERED ' + datetime.datetime.now().isoformat() + ' ===\\n')\n"
        f"  r = subprocess.run([sys.executable, {BUF_PY!r}, '--thread-json', {staged_json!r}, '--mode', 'shareNow'], capture_output=True, text=True)\n"
        f"  lf.write('RC=' + str(r.returncode) + '\\n' + r.stdout + r.stderr + '\\n')\n"
    )
    dt = datetime.datetime.fromisoformat(args.run_at[:19])
    ps = (
        f"$a = New-ScheduledTaskAction -Execute '{sys.executable}' -Argument '\"{runner_py}\"';"
        f"$t = New-ScheduledTaskTrigger -Once -At ([datetime]'{dt.strftime('%Y-%m-%d %H:%M:%S')}');"
        f"$s = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries;"
        f"Register-ScheduledTask -TaskName '{args.job_id}' -Action $a -Trigger $t -Settings $s -Force | Out-Null;"
        f"Write-Output 'X_LOCAL_TASK_SCHEDULED_OK'"
    )
    r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True, check=True)
    print(json.dumps({"status": "X_LOCAL_SCHEDULED", "job_id": args.job_id, "run_at": args.run_at, "out": r.stdout.strip()}))


if __name__ == "__main__":
    main()

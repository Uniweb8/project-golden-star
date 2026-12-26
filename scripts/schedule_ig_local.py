r"""
BharatLens HQ — Zero-Permission Instagram Delayed Scheduler (Meta Graph API + Windows Task Scheduler)
- Avoids Meta anti-spam throttling by spacing IG Reels/Photos 6+ hours apart WITHOUT opening any browser!
- Copies the IG MP4 into `workspace/06_scheduled_queue/<job_id>/` so main SSD cleanup never breaks the scheduled job.
- Registers a silent Windows Scheduled Task (`-StartWhenAvailable` so even if laptop sleeps at trigger time, it runs automatically on wake!),
  publishes via direct `meta_auto_upload.py --ig-reel-file` + `--ig-photo-url`, logs result, and auto-deletes the staged MP4 after success.
"""
import argparse, datetime, json, os, shutil, subprocess, sys

BASE = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star"
QUEUE_ROOT = os.path.join(BASE, "workspace", "06_scheduled_queue")
META_PY = os.path.join(BASE, "scripts", "meta_auto_upload.py")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--job-id", required=True, help="e.g. BharatLens_IG_D4L2_1600")
    ap.add_argument("--run-at", required=True, help="Local ISO time e.g. 2026-12-26T16:00:00")
    ap.add_argument("--reel-file", required=True)
    ap.add_argument("--photo-url", required=True)
    ap.add_argument("--caption-file", required=True)
    args = ap.parse_args()

    job_dir = os.path.join(QUEUE_ROOT, args.job_id)
    os.makedirs(job_dir, exist_ok=True)
    staged_mp4 = os.path.join(job_dir, os.path.basename(args.reel_file))
    staged_cap = os.path.join(job_dir, "caption.txt")
    shutil.copy2(args.reel_file, staged_mp4)
    shutil.copy2(args.caption_file, staged_cap)

    runner_py = os.path.join(job_dir, "run_publish.py")
    log_path = os.path.join(job_dir, "publish_log.txt")
    runner_code = f'''import datetime, os, subprocess, sys
log = {log_path!r}
with open(log, "a", encoding="utf-8") as lf:
    lf.write(f"=== TRIGGERED AT {{datetime.datetime.now().isoformat()}} ===\\n")
    r1 = subprocess.run([sys.executable, {META_PY!r}, "--ig-reel-file", {staged_mp4!r}, "--caption-file", {staged_cap!r}], capture_output=True, text=True)
    lf.write("IG_REEL_RC=" + str(r1.returncode) + "\\n" + r1.stdout + r1.stderr + "\\n")
    r2 = subprocess.run([sys.executable, {META_PY!r}, "--ig-photo-url", {args.photo_url!r}, "--caption-file", {staged_cap!r}], capture_output=True, text=True)
    lf.write("IG_PHOTO_RC=" + str(r2.returncode) + "\\n" + r2.stdout + r2.stderr + "\\n")
    if r1.returncode == 0 and os.path.exists({staged_mp4!r}):
        os.remove({staged_mp4!r})
        lf.write("STAGED_MP4_CLEANED_OK\\n")
'''
    with open(runner_py, "w", encoding="utf-8") as f:
        f.write(runner_code)

    dt = datetime.datetime.fromisoformat(args.run_at)
    py_exe = sys.executable.replace("python.exe", "pythonw.exe")
    if not os.path.exists(py_exe):
        py_exe = sys.executable

    ps_cmd = (
        f'$act = New-ScheduledTaskAction -Execute "{py_exe}" -Argument \'"{runner_py}"\'; '
        f'$trig = New-ScheduledTaskTrigger -Once -At ([datetime]::ParseExact("{dt.strftime("%Y-%m-%d %H:%M:%S")}", "yyyy-MM-dd HH:mm:ss", $null)); '
        f'$set = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries; '
        f'Register-ScheduledTask -TaskName "{args.job_id}" -Action $act -Trigger $trig -Settings $set -Force | Out-Null; '
        f'Get-ScheduledTask -TaskName "{args.job_id}" | Select-Object TaskName, State | ConvertTo-Json'
    )
    res = subprocess.run(["powershell", "-NoProfile", "-Command", ps_cmd], capture_output=True, text=True, check=True)
    print(json.dumps({
        "status": "IG_ZERO_PROMPT_SCHEDULED",
        "task_name": args.job_id,
        "run_at": args.run_at,
        "staged_mp4": staged_mp4,
        "photo_url": args.photo_url,
        "log_path": log_path,
        "task_info": res.stdout.strip(),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

import os, subprocess

Q = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\06_scheduled_queue"
schedule_map = {
    "BharatLens_IG_D4L4_0900": "2026-12-27 09:30:00",
    "BharatLens_IG_D4L5_1600": "2026-12-27 20:30:00",
    "BharatLens_IG_D5L1_0800": "2026-12-28 09:30:00",
    "BharatLens_IG_D5L2_1230": "2026-12-28 20:30:00",
    "BharatLens_IG_D5L3_2130": "2026-12-29 09:30:00",
}
for job, dt_str in schedule_map.items():
    rp = os.path.join(Q, job, "run_publish.py")
    if os.path.exists(rp):
        txt = open(rp, encoding="utf-8").read()
        lines = [ln for ln in txt.splitlines() if "--ig-photo-url" not in ln and "IG_PHOTO_RC=" not in ln]
        open(rp, "w", encoding="utf-8").write("\n".join(lines) + "\n")
        ps = f'$trig = New-ScheduledTaskTrigger -Once -At ([datetime]::ParseExact("{dt_str}", "yyyy-MM-dd HH:mm:ss", $null)); Set-ScheduledTask -TaskName "{job}" -Trigger $trig | Out-Null'
        subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)
        print("UPDATED_IG_TASK:", job, "->", dt_str, "(Reel-Only, 0 Duplicate Photo)")

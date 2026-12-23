"""Pull the last 28 days of per-video numbers into stats/weekly.csv and stats/summary.md."""
import csv
import datetime

from common import ROOT, state
from yt import analytics

end = datetime.date.today()
start = end - datetime.timedelta(days=28)
resp = analytics().reports().query(
    ids="channel==MINE", startDate=start.isoformat(), endDate=end.isoformat(),
    metrics="views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained",
    dimensions="video", sort="-views", maxResults=25,
).execute()

names = {v["youtube_id"]: k for k, v in state().items()}
rows = [[end.isoformat(), r[0], names.get(r[0], "")] + r[1:] for r in resp.get("rows", [])]

stats_dir = ROOT / "stats"
stats_dir.mkdir(exist_ok=True)
csv_path = stats_dir / "weekly.csv"
new_file = not csv_path.exists()
with csv_path.open("a", newline="") as f:
    w = csv.writer(f)
    if new_file:
        w.writerow(["date", "video_id", "video", "views", "minutes_watched",
                    "avg_view_seconds", "avg_view_percent", "subs_gained"])
    w.writerows(rows)

lines = [f"# Stats for the 28 days to {end.isoformat()}", "",
         "| Video | Views | Avg view % | Subs gained |", "| --- | --- | --- | --- |"]
for r in rows:
    lines.append(f"| {r[2] or r[1]} | {r[3]} | {float(r[6]):.0f}% | {r[7]} |")
if not rows:
    lines.append("| No data yet | | | |")
(stats_dir / "summary.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))

"""Print the ids of the next N unpublished videos in queue.yaml, one per line.

Usage: python next_videos.py [N]   (N defaults to videos_per_batch in config.yaml, or 12)
"""
import sys

import yaml

from common import ROOT, config, state

n = int(sys.argv[1]) if len(sys.argv) > 1 else int(config().get("videos_per_batch", 12))
order = yaml.safe_load((ROOT / "queue.yaml").read_text())["order"]
done = state()
left = [v for v in order if v not in done]
if not left:
    print("::error::The queue is empty. Add new videos to queue.yaml.", file=sys.stderr)
    sys.exit(1)
if len(left) <= n:
    print(f"::warning::Only {len(left)} video(s) left in the queue. Add more to queue.yaml.", file=sys.stderr)
for v in left[:n]:
    print(v)

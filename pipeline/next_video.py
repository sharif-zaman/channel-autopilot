"""Print the id of the next video in queue.yaml that has not been published yet."""
import sys

import yaml

from common import ROOT, state

order = yaml.safe_load((ROOT / "queue.yaml").read_text())["order"]
done = state()
left = [v for v in order if v not in done]
if not left:
    print("::error::The queue is empty. Add new videos to queue.yaml.", file=sys.stderr)
    sys.exit(1)
if len(left) <= 1:
    print("::warning::Only one video is left in the queue. Time for the next monthly batch.", file=sys.stderr)
print(left[0])

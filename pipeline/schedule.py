"""Work out when the next video should go public.

Rule: one video every `days_between` days (default 2) at `publish_hour_utc` (default 15:00 UTC).
The next slot is `days_between` days after the latest video already uploaded or scheduled,
but never earlier than tomorrow, so a late approval never schedules something in the past.

Usage:
  python schedule.py next            print the next slot as an ISO time, for example 2027-01-05T15:00:00Z
  python schedule.py mode           print "manual" (default) or "auto" from publish_mode in config.yaml
  python schedule.py preview N       print the next N slots, assuming each is booked in turn
"""
import datetime as dt
import sys

from common import config, state

FMT = "%Y-%m-%dT%H:%M:%SZ"


def _parse(text):
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00")).astimezone(dt.timezone.utc)


def latest_slot(done):
    """Latest publish time recorded in state, or None."""
    times = []
    for entry in done.values():
        raw = entry.get("publish_at") or entry.get("uploaded_at")
        if raw:
            times.append(_parse(raw))
    return max(times) if times else None


def next_slot(done, now=None, cfg=None):
    cfg = cfg or config()
    hour = int(cfg.get("publish_hour_utc", 15))
    gap = int(cfg.get("days_between", 2))
    now = now or dt.datetime.now(dt.timezone.utc)
    at = lambda day: dt.datetime.combine(day, dt.time(hour), tzinfo=dt.timezone.utc)
    slot = at(now.date() + dt.timedelta(days=1))
    last = latest_slot(done)
    if last is not None:
        after_last = at(last.date() + dt.timedelta(days=gap))
        slot = max(slot, after_last)
    return slot


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "next"
    done = state()
    if cmd == "next":
        print(next_slot(done).strftime(FMT))
    elif cmd == "mode":
        print("auto" if config().get("publish_mode") == "auto" else "manual")
    elif cmd == "preview":
        fake = dict(done)
        for i in range(int(sys.argv[2])):
            slot = next_slot(fake)
            print(slot.strftime(FMT))
            fake[f"preview-{i}"] = {"publish_at": slot.strftime(FMT)}
    else:
        sys.exit(__doc__)

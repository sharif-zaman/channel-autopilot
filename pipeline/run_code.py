"""Compile and run the video's Java code for real, then check the output backs up the narration."""
import json
import subprocess
import sys
import time

from common import ROOT, outdir, spec

vid = sys.argv[1]
s = spec(vid)
code = ROOT / "videos" / vid / "code"
out = outdir(vid)
classes = out / "classes"
classes.mkdir(exist_ok=True)

sources = [str(p) for p in code.glob("*.java")]
subprocess.run(["javac", "-d", str(classes)] + sources, check=True)

start = time.time()
run = subprocess.run(["java", "-cp", str(classes), s["main_class"]],
                     capture_output=True, text=True, timeout=120)
elapsed = time.time() - start
if run.returncode != 0:
    print(run.stderr, file=sys.stderr)
    sys.exit("The Java program failed. Fix the code before publishing.")

text = run.stdout.rstrip("\n")
missing = [e for e in s.get("expect", []) if e not in text]
if missing:
    sys.exit(f"Program output no longer contains {missing}. The narration quotes these numbers.")

(out / "run.txt").write_text(text + "\n")
(out / "run.json").write_text(json.dumps({"seconds": round(elapsed, 2), "lines": len(text.splitlines())}))
print(f"Ran {s['main_class']} in {elapsed:.2f}s, {len(text.splitlines())} lines of output")

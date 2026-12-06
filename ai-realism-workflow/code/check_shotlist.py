#!/usr/bin/env python3
"""Validate a timed shot list: continuous windows, last end == duration, every shot names assets that exist."""
import json, sys
d = json.load(open(sys.argv[1]))
assets = set(d["assets"]); t = 0.0; probs = []
for s in d["shots"]:
    if abs(s["start"] - t) > 1e-6: probs.append("gap/overlap before %s" % s["id"])
    for a in s.get("uses", []):
        if a not in assets: probs.append("%s uses unknown asset %s" % (s["id"], a))
    t = s["end"]
if abs(t - d["duration"]) > 1e-6: probs.append("last shot ends %.2f, duration %.2f" % (t, d["duration"]))
print("\n".join(probs) or "OK"); sys.exit(1 if probs else 0)

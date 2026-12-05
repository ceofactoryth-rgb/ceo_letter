#!/usr/bin/env python3
"""Insert time into a scene's timeline, so a voice line can be spoken at its natural pace.

    python3 retime.py sceneXX/scene.json 7.5:0.2 9.5:0.3 ...

Each AT:DELTA adds DELTA seconds at time AT (times are the ORIGINAL timeline). Every absolute time
at or after AT moves later by DELTA: shot and caption start/end, freeze_at, audio.silence.
A shot or caption that spans AT simply gets longer. Overlay t0/t1, roll and card timings are
relative to their shot, so they need no change.

Shot headings "#### S13 · 40.4–45.9 ·" in 04_shotlist_prompts.md next to scene.json are updated too.
"""
import json, os, re, sys


def fmt(v):
    """45.0 -> "45.0", 41.85 -> "41.85" (keep at least one decimal, like the headings)."""
    t = f"{v:.2f}".rstrip("0")
    return t + "0" if t.endswith(".") else t


def main():
    path = sys.argv[1]
    ins = [(float(a), float(b)) for a, b in (x.split(":") for x in sys.argv[2:])]

    def f(t):
        return round(t + sum(d for at, d in ins if t >= at - 1e-6), 2)

    s = json.load(open(path, encoding="utf-8"))
    for sh in s["shots"]:
        sh["start"], sh["end"] = f(sh["start"]), f(sh["end"])
        if sh.get("freeze_at") is not None:
            sh["freeze_at"] = f(sh["freeze_at"])
    for c in s["captions"]:
        c["start"], c["end"] = f(c["start"]), f(c["end"])
    a = s.get("audio") or {}
    if a.get("silence"):
        a["silence"] = [[f(x), f(y)] for x, y in a["silence"]]
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(s, fh, ensure_ascii=False, indent=1)
        fh.write("\n")

    md = os.path.join(os.path.dirname(path), "04_shotlist_prompts.md")
    if os.path.exists(md):
        txt = open(md, encoding="utf-8").read()
        txt = re.sub(r"^(#### S\w+ · )([\d.]+)–([\d.]+)",
                     lambda m: f"{m.group(1)}{fmt(f(float(m.group(2))))}–{fmt(f(float(m.group(3))))}", txt, flags=re.M)
        open(md, "w", encoding="utf-8").write(txt)
    print(f"total {s['shots'][-1]['end']} s, +{sum(d for _, d in ins):.2f} s")


if __name__ == "__main__":
    main()

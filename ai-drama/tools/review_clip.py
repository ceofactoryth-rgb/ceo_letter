#!/usr/bin/env python3
"""QC of a rendered clip against its scene.json.

    python3 ai-drama/tools/review_clip.py CLIP.mp4 ai-drama/scene03/scene.json OUTDIR [--no-scribe]

Writes OUTDIR/<shot>_0..2.jpg (20/55/90% of each shot) and OUTDIR/sheet_N.jpg (4 shots per sheet),
prints integrated loudness / LRA / true peak, the max level inside each audio.silence window, and
(unless --no-scribe) an ElevenLabs Scribe transcript compared row by row with the captions, flagging
rows below 0.9 and voice that runs more than 0.15 s past its caption end.

Targets: about -14 LUFS, true peak below -1 dBFS, silence windows below -80 dB.
Look at every sheet yourself, then crop 2x at 1080 on hands, faces and character edges on dark backgrounds.
"""
import difflib, json, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "Kanit-SemiBold.ttf")


def run(*a):
    return subprocess.run(a, capture_output=True, text=True)


def main():
    V, SJ, D = sys.argv[1:4]
    os.makedirs(D, exist_ok=True)
    s = json.load(open(SJ, encoding="utf-8"))
    shots, caps = s["shots"], s["captions"]
    font = FONT.replace("\\", "/").replace(":", "\\:")
    for sh in shots:
        a, b = sh["start"], sh["end"]
        for k, p in enumerate((0.2, 0.55, 0.9)):
            t = a + (b - a) * p
            run("ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", V, "-frames:v", "1", "-vf",
                f"scale=270:480,drawtext=fontfile='{font}':text='{sh['id']} {t:.1f}':x=6:y=6:fontsize=20:"
                "fontcolor=yellow:box=1:boxcolor=black@0.6", os.path.join(D, f"{sh['id']}_{k}.jpg"))
    ids = [sh["id"] for sh in shots]
    for n in range(0, len(ids), 4):
        grp, inputs = ids[n:n + 4], []
        for i in grp:
            for k in range(3):
                inputs += ["-i", os.path.join(D, f"{i}_{k}.jpg")]
        cnt = len(grp) * 3
        lay = "|".join(f"{(j % 6) * 270}_{(j // 6) * 480}" for j in range(cnt))
        run("ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex",
            f"xstack=inputs={cnt}:layout={lay}:fill=black", os.path.join(D, f"sheet_{n // 4 + 1}.jpg"))
    r = run("ffmpeg", "-hide_banner", "-i", V, "-af", "ebur128=peak=true", "-f", "null", "-")
    print(re.sub(r"\s+", " ", r.stderr[r.stderr.rfind("Summary:"):])[:300])
    for a, b in (s.get("audio") or {}).get("silence") or []:
        r = run("ffmpeg", "-hide_banner", "-ss", str(a + 0.03), "-t", str(b - a - 0.06), "-i", V,
                "-af", "volumedetect", "-f", "null", "-")
        m = re.search(r"max_volume: (\S+) dB", r.stderr)
        print(f"silence {a}-{b}: max {m.group(1) if m else '?'} dB")
    if "--no-scribe" in sys.argv:
        return
    from eleven import scribe
    t16 = os.path.join(D, "track_16k.wav")
    run("ffmpeg", "-v", "error", "-y", "-i", V, "-vn", "-ac", "1", "-ar", "16000", t16)
    ws = scribe(t16)
    norm = lambda x: re.sub(r"[\s!.,…?\"'“”]", "", x)
    END, bad = shots[-1]["end"], []
    for i, c in enumerate(caps):
        lo = c["start"] - 0.05
        hi = (caps[i + 1]["start"] - 0.05) if i + 1 < len(caps) else END + 1
        hw = [w for w in ws if lo <= w["start"] < hi]
        heard = "".join(w["text"] for w in hw)
        ratio = difflib.SequenceMatcher(None, norm(c["th"]), norm(heard)).ratio()
        last = max((w["end"] for w in hw), default=0)
        over = f" ends {last:.2f} > cap {c['end']}" if last > c["end"] + 0.15 else ""
        print(f"{i + 1:02d} {c['start']:5.2f}-{c['end']:5.2f} {ratio:.2f}{'  <<<' if ratio < 0.9 else ''}{over}"
              f" | {heard.strip()} | exp: {c['th']}")
        if ratio < 0.9:
            bad.append(i + 1)
    print("rows < 0.9:", bad, "(digits in captions score low; check the spoken words)")


if __name__ == "__main__":
    main()

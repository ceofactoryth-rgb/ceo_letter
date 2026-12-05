#!/usr/bin/env python3
"""Make a scene's voice-over with ElevenLabs, one file per caption row, fitted to the timeline.

    python3 ai-drama/tools/vo_eleven.py ai-drama/scene04 [--out DIR] [--rows 06,12]

Reads sceneXX/scene.json (captions with "n" and "start") and sceneXX/vo_lines.json (speaker + text with
[emotion tags]). Writes DIR/fit/NN.wav (default DIR = sceneXX/vo_build), DIR/track.wav and DIR/report.json.
The renderer places DIR/fit/NN.wav by setting audio.vo_dir in scene.json (an absolute path works).
Voice files are never committed: this repo is public.

Per row: generate, trim leading/trailing silence, squeeze inner pauses to 0.14 s and drop a lone
trailing breath. If still more than 8% over its room, retake with [quickly] and speed 1.1 (up to 2 retakes)
and keep the shortest. Then atempo up to 1.15 to fit. "STILL_LONG" in the report means the timeline must
grow: use retime.py, do not speed the voice up further.

Room for a row = next caption start (or the start of a scripted silence, minus 0.05 s) minus its start.
Deliberate pauses that are not in audio.silence and the final fade are NOT known to this script: check them.

Finally the whole track is transcribed with ElevenLabs Scribe and compared row by row with the script.
Phone filters, echo and other effects are added at mix time, not here.
"""
import argparse, difflib, json, os, re, shutil, subprocess, sys, wave
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eleven import tts, scribe

SR = 44100
TRIM = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,"
        "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse")


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)


def read_wav(path):
    w = wave.open(path)
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return x, w.getframerate()


def write_wav(path, x, sr=SR):
    o = wave.open(path, "wb")
    o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr)
    o.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()


def squeeze(src, dst, maxgap=0.14):
    """Shrink inner pauses (< -40 dBFS) to maxgap, drop a lone quiet trailing breath, short fades."""
    x, sr = read_wav(src)
    win = int(sr * 0.01)
    loud = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(win) / win, mode="same")) + 1e-9) > -40
    segs, i, n = [], 0, len(x)
    while i < n:
        if loud[i]:
            j = i
            while j < n and loud[j]:
                j += 1
            segs.append([i, j]); i = j
        else:
            i += 1
    m = []
    for s in segs:
        if m and (s[0] - m[-1][1]) / sr < maxgap:
            m[-1][1] = s[1]
        else:
            m.append(s)
    m = [s for s in m if (s[1] - s[0]) / sr >= 0.04] or [[0, n]]
    if len(m) > 1:
        a, b = m[-1]
        gap = (a - m[-2][1]) / sr
        peak = 20 * np.log10(np.abs(x[a:b]).max() + 1e-9)
        main = 20 * np.log10(np.abs(x[m[0][0]:m[-2][1]]).max() + 1e-9)
        if gap > 0.3 and (b - a) / sr < 0.45 and peak < main - 12:
            m = m[:-1]
    pad, padend, fi, fo = int(sr * 0.02), int(sr * 0.07), int(sr * 0.008), int(sr * 0.02)
    out = []
    for k, (a, b) in enumerate(m):
        seg = x[max(0, a - pad):min(n, b + padend)].copy()
        seg[:fi] *= np.linspace(0, 1, fi); seg[-fo:] *= np.linspace(1, 0, fo)
        if k:
            out.append(np.zeros(int(sr * maxgap), np.float32))
        out.append(seg)
    write_wav(dst, np.concatenate(out), sr)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scene_dir")
    ap.add_argument("--out")
    ap.add_argument("--rows", help="only (re)make these rows, e.g. 06,12 (their raw files are regenerated)")
    a = ap.parse_args()
    scene = json.load(open(os.path.join(a.scene_dir, "scene.json"), encoding="utf-8"))
    L = json.load(open(os.path.join(a.scene_dir, "vo_lines.json"), encoding="utf-8"))["lines"]
    caps, END = scene["captions"], scene["shots"][-1]["end"]
    D = a.out or os.path.join(a.scene_dir, "vo_build")
    os.makedirs(os.path.join(D, "fit"), exist_ok=True)
    only = set(f"{int(r):02d}" for r in a.rows.split(",")) if a.rows else None
    SIL = (scene.get("audio") or {}).get("silence") or []

    def room(i):
        c = caps[i]
        nxt = caps[i + 1]["start"] if i + 1 < len(caps) else END
        for s0, _ in SIL:
            if c["start"] < s0 < nxt:
                nxt = s0 - 0.05
        return nxt - c["start"]

    def process(raw, tag):
        t = os.path.join(D, f"{tag}_t.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", TRIM, "-ar", str(SR), "-ac", "1", t], check=True)
        out = os.path.join(D, f"{tag}.wav")
        squeeze(t, out)
        return out, dur(out)

    report, canvas = [], np.zeros(int((END + 1) * SR), np.float32)
    for i, c in enumerate(caps):
        n = f"{c['n']:02d}"
        spk, text = L[n]["speaker"], L[n]["text"]
        dst = os.path.join(D, "fit", f"{n}.wav")
        if only is None or n in only:
            rm = room(i)
            raw = os.path.join(D, f"raw_{n}.mp3")
            if only or not os.path.exists(raw):
                tts(spk, text, raw)
            best, bd = process(raw, n)
            takes = 1
            if bd > rm * 1.08:
                fast = re.sub(r"\[(.*?)\]", lambda m: "[" + re.sub(r",?\s*slow(ly)?", "", m.group(1)).strip(", ")
                              + ", quickly]", text, count=1)
                for k in (1, 2):
                    r2 = os.path.join(D, f"raw_{n}_q{k}.mp3")
                    if only or not os.path.exists(r2):
                        tts(spk, fast, r2, speed=1.1)
                    f2, d2 = process(r2, f"{n}_q{k}"); takes += 1
                    if d2 < bd:
                        best, bd = f2, d2
                    if bd <= rm * 1.08:
                        break
            target, note = rm - 0.04, ""
            if bd > target:
                t = min(bd / target, 1.15)
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", best, "-af", f"atempo={t:.4f}",
                                "-ar", str(SR), "-ac", "1", dst], check=True)
                note = f"atempo {t:.2f}" + (" STILL_LONG" if bd / target > 1.15 else "")
            else:
                shutil.copy(best, dst)
            report.append([n, spk, round(dur(dst), 2), round(rm, 2), takes, note])
            print(*report[-1], flush=True)
        if os.path.exists(dst):
            x, _ = read_wav(dst)
            s = int(c["start"] * SR)
            canvas[s:s + len(x)] += x[:len(canvas) - s]
    track = os.path.join(D, "track.wav")
    write_wav(track, canvas[:int(END * SR)])
    t16 = os.path.join(D, "track_16k.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", track, "-ar", "16000", "-ac", "1", t16], check=True)
    ws = scribe(t16)
    norm = lambda s: re.sub(r"[\s!.,…?\"'“”]", "", s)
    check = []
    print("\nScribe row check (rows below 1.00):")
    for i, c in enumerate(caps):
        lo = c["start"] - 0.05
        hi = (caps[i + 1]["start"] - 0.05) if i + 1 < len(caps) else END + 1
        heard = "".join(w["text"] for w in ws if lo <= w["start"] < hi)
        exp = re.sub(r"\[.*?\]", "", L[f"{c['n']:02d}"]["text"])
        ratio = max(difflib.SequenceMatcher(None, norm(e), norm(heard)).ratio() for e in (exp, c["th"]))
        check.append([c["n"], round(ratio, 2), heard.strip(), c["th"]])
        if ratio < 0.999:
            print(f"  {c['n']:02d} {ratio:.2f}  heard: {heard.strip()}  | expected: {c['th']}")
    json.dump({"rows": report, "scribe": check}, open(os.path.join(D, "report.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("rows below 0.9 (listen to these):", [r[0] for r in check if r[1] < 0.9])
    print("Numbers written as digits in captions score low but are fine if the spoken words are right.")


if __name__ == "__main__":
    main()

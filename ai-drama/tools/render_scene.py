#!/usr/bin/env python3
"""render_scene.py — Opus's editing tool for the "ถ้าคุณ…" AI drama format.

Reads a scene JSON (shot list + captions) and renders a 9:16 video:
  * each shot uses, in order of preference: clips/<ID>.mp4 (image-to-video output),
    shots/<ID>.png|jpg|webp (still image -> smooth sub-pixel Ken Burns move),
    or a generated placeholder storyboard card (animatic mode)
  * "card" shots render an infographic card (final quality, no AI image needed)
  * film look: vignette + grain, transitions (cut / fade_black / flash_white)
  * captions burned in with libass in the house style: white / yellow / red box,
    centred at ~62% height, optional English line underneath
  * also writes .ass, Thai .srt, English .srt and a storyboard contact sheet

Usage:
  python3 render_scene.py ai-drama/scene01/scene.json [--out path.mp4] [--no-en]
         [--preview-scale 0.5] [--temp-audio]
"""
import argparse
import json
import math
import os
import random
import subprocess
import sys
import unicodedata

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")
FONT_BOLD = os.path.join(FONT_DIR, "Kanit-Bold.ttf")
FONT_SEMI = os.path.join(FONT_DIR, "Kanit-SemiBold.ttf")
FONT_MED = os.path.join(FONT_DIR, "Kanit-Medium.ttf")

# scene palettes (from 00_style_reference.md / Sonnet's set bible)
PALETTES = {
    "living": ((0x1B, 0x24, 0x40), (0x2A, 0x4A, 0x55)),
    "alley": ((0x14, 0x1C, 0x30), (0x2D, 0x41, 0x47)),
    "kitchen": ((0x5A, 0x34, 0x1E), (0xE7, 0xA3, 0x5A)),
    "kitchen_bt": ((0x1E, 0x26, 0x3A), (0x3A, 0x4A, 0x52)),
    "phone": ((0x10, 0x14, 0x22), (0x3A, 0x4E, 0x66)),
    "card": ((0x1A, 0x1F, 0x2E), (0x30, 0x38, 0x4A)),
    "black": ((0x08, 0x0A, 0x10), (0x12, 0x15, 0x1E)),
}
WHITE = (255, 255, 255)
YELLOW = (0xF2, 0xC1, 0x4E)
RED = (0xD6, 0x45, 0x45)
CREAM = (0xF4, 0xEF, 0xE4)
INK = (0x24, 0x26, 0x30)
MAROON = (0x8E, 0x2B, 0x2B)
GREEN = (0x3F, 0xB5, 0x6E)
NAMED = {"white": WHITE, "yellow": YELLOW, "red": RED, "cream": CREAM, "ink": INK, "maroon": MAROON,
         "green": GREEN, "black": (0, 0, 0), "blue": (0x4A, 0x7F, 0xA8), "cold": (0x50, 0x6E, 0xAA)}
LIBASS_SCALE = 0.63  # measured: libass/PIL rendered width ratio for Kanit


# ---------------------------------------------------------------- helpers
def clusters(text):
    """Split into grapheme-ish clusters so Thai marks never get separated."""
    out = []
    for ch in text:
        if out and unicodedata.category(ch) in ("Mn", "Mc"):
            out[-1] += ch
        else:
            out.append(ch)
    return out


LEADING_VOWELS = set("เแโใไ")


def wrap(draw, text, font, max_w):
    """Wrap Thai/English text: prefer spaces, fall back to cluster breaks."""
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split(" "):
            trial = (cur + " " + word) if cur else word
            if draw.textlength(trial, font=font) <= max_w:
                cur = trial
                continue
            if cur:
                lines.append(cur)
                cur = ""
            # word alone too long -> break by clusters
            piece = ""
            cl = clusters(word)
            for i, c in enumerate(cl):
                if draw.textlength(piece + c, font=font) > max_w and piece:
                    # never end a line on a leading vowel
                    if piece[-1] in LEADING_VOWELS and len(piece) > 1:
                        lines.append(piece[:-1])
                        piece = piece[-1] + c
                    else:
                        lines.append(piece)
                        piece = c
                else:
                    piece += c
            cur = piece
        if cur:
            lines.append(cur)
    return lines


def rgba(c, alpha=255):
    """Colour from a name ("white", "maroon"…) or a [r, g, b(, a)] list."""
    if isinstance(c, str):
        return NAMED[c] + (alpha,)
    c = tuple(int(v) for v in c)
    return c if len(c) == 4 else c + (alpha,)


def mix(a, b, k):
    """Blend colour a toward b by k (0 = a, 1 = b)."""
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def ease(t, kind="smooth"):
    t = max(0.0, min(1.0, t))
    if kind == "linear":
        return t
    return t * t * (3 - 2 * t)


def gradient(w, h, top, bottom):
    img = Image.new("RGB", (w, h), top)
    px = ImageDraw.Draw(img)
    for y in range(h):
        k = y / (h - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * k) for i in range(3))
        px.line([(0, y), (w, y)], fill=c)
    return img


def cover(img, w, h):
    """Scale image to cover w x h (no crop yet)."""
    s = max(w / img.width, h / img.height)
    return img.resize((max(w, round(img.width * s)), max(h, round(img.height * s))), Image.LANCZOS)


def find_asset(base, folder, sid, exts):
    for e in exts:
        p = os.path.join(base, folder, sid + e)
        if os.path.exists(p):
            return p
    return None


# ---------------------------------------------------------------- shot sources
def placeholder(shot, W, H, scale_note=""):
    top, bottom = PALETTES.get(shot.get("scene", "living"), PALETTES["living"])
    img = gradient(W, H, top, bottom)
    d = ImageDraw.Draw(img)
    big = ImageFont.truetype(FONT_BOLD, int(W * 0.30))
    d.text((W / 2, H * 0.80), shot["id"], font=big, fill=tuple(min(255, c + 22) for c in bottom), anchor="mm")
    # description panel in the upper area (captions live at ~62%)
    f_head = ImageFont.truetype(FONT_SEMI, int(W * 0.040))
    f_body = ImageFont.truetype(FONT_MED, int(W * 0.036))
    pad = int(W * 0.06)
    box_w = W - 2 * pad
    lines = wrap(d, shot.get("label", ""), f_body, box_w - 2 * pad)[:9]
    lh = int(W * 0.052)
    box_h = int(W * 0.12) + lh * len(lines) + pad
    y0 = int(H * 0.08)
    panel = Image.new("RGBA", (box_w, box_h), (0, 0, 0, 0))
    pd = ImageDraw.Draw(panel)
    pd.rounded_rectangle([0, 0, box_w - 1, box_h - 1], radius=int(W * 0.03), fill=(10, 12, 20, 165),
                         outline=(255, 255, 255, 60), width=2)
    img.paste(panel, (pad, y0), panel)
    head = f'{shot["id"]} · {shot["start"]:.1f}–{shot["end"]:.1f}s · {shot.get("scene", "")} · {shot.get("move", "static")}'
    d.text((pad * 2, y0 + pad * 0.8), head, font=f_head, fill=YELLOW)
    y = y0 + pad * 0.8 + int(W * 0.075)
    for ln in lines:
        d.text((pad * 2, y), ln, font=f_body, fill=(235, 235, 240))
        y += lh
    d.text((W / 2, H * 0.965), "ANIMATIC · ภาพตัวอย่างชั่วคราว" + scale_note, font=f_head,
           fill=(255, 255, 255, 90), anchor="mm")
    return img


def card_background(W, H, base=None):
    """Blurred, darkened scene behind an infographic card (or a plain gradient)."""
    if base is None:
        top, bottom = PALETTES["card"]
        return gradient(W, H, top, bottom)
    bg = cover(base, W, H)
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    bg = bg.filter(ImageFilter.GaussianBlur(int(W * 0.02)))
    return Image.blend(bg, Image.new("RGB", (W, H), (10, 12, 20)), 0.45)


BAR_COLORS = {"blue": (0x4A, 0x7F, 0xA8), "orange": (0xE5, 0x8A, 0x3C), "red": RED, "grey": (0x9A, 0x96, 0x8E)}


def count_up(text, k):
    """Animate the first number in text (e.g. "37,947 คน") from 0 to its value; k = 0..1."""
    import re
    mt = re.search(r"\d[\d,]*", text)
    if not mt or k >= 1:
        return text
    digits = mt.group().replace(",", "")
    v = round(int(digits) * k)
    s = f"{v:,}" if "," in mt.group() else str(v)
    return text[:mt.start()] + s + text[mt.end():]


def card_panel(card, W, sec):
    """House-style infographic card. `sec` = seconds since the card appeared.

    Timed options (seconds since the card appeared):
      reveal   [t1, t2, …]  body paragraphs (split on "\\n") fade in at these times; with fewer times
                            than paragraphs the first paragraph shows at once and the times start at the 2nd
      rows[i].hl_at          row i gets a highlight band from that time
      count_up true          the first number in "big" counts up from 0
      count_at [start, dur]  when it counts (default [0.35, 1.0])
      compact  true          shorter rows for long lists (e.g. 6 rows)
      bars[i].show_value     false hides the % at the end of a bar
    """
    m = int(W * 0.08)
    cw = W - 2 * m
    p = int(W * 0.055)
    inner = cw - 2 * p
    compact = card.get("compact", False)
    f_tag = ImageFont.truetype(FONT_SEMI, int(W * 0.030))
    f_title = ImageFont.truetype(FONT_BOLD, int(W * 0.050))
    f_big = ImageFont.truetype(FONT_BOLD, int(W * 0.150))
    f_rowbig = ImageFont.truetype(FONT_BOLD, int(W * (0.062 if compact else 0.085)))
    f_body = ImageFont.truetype(FONT_MED, int(W * 0.038))
    f_row = ImageFont.truetype(FONT_MED, int(W * 0.033))
    f_src = ImageFont.truetype(FONT_MED, int(W * 0.026))
    md = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    title_l = wrap(md, card.get("title", ""), f_title, inner)
    big_text = card.get("big", "")
    big_l = wrap(md, big_text, f_big, inner) if big_text else []
    if big_l and card.get("count_up"):
        c0, cd = card.get("count_at", [0.35, 1.0])
        k = ease((sec - c0) / max(0.01, cd))
        big_l = [count_up(ln, k) for ln in big_l]
    # body paragraphs keep their index so later ones can be revealed on cue
    paras = [para for para in card.get("body", "").split("\n") if para.strip()]
    body_l = [(pi, ln) for pi, para in enumerate(paras) for ln in wrap(md, para, f_body, inner)]
    reveal = list(card.get("reveal", []))
    if len(reveal) < len(paras):  # fewer times than paragraphs: the first paragraph shows at once
        reveal = [0.0] + reveal
    src_l = wrap(md, card.get("source", ""), f_src, inner)
    rows = card.get("rows", [])
    row_x = int(W * (0.12 if compact else 0.25))
    row_label_w = inner - row_x
    row_ls = [wrap(md, r.get("text", ""), f_row, row_label_w) for r in rows]
    bars = card.get("bars", [])
    lh_t, lh_big, lh_b, lh_s = int(W * 0.068), int(W * 0.17), int(W * 0.054), int(W * 0.038)
    row_min = int(W * (0.068 if compact else 0.105))
    row_h = [max(row_min, len(ls) * int(W * 0.045) + int(W * 0.02)) for ls in row_ls]
    h = (p + int(W * 0.075) + len(title_l) * lh_t + len(big_l) * lh_big + len(body_l) * lh_b + sum(row_h)
         + len(bars) * int(W * 0.085) + int(W * 0.035) + len(src_l) * lh_s + p + 11)
    panel = Image.new("RGBA", (cw, h), (0, 0, 0, 0))
    pd = ImageDraw.Draw(panel)
    r = int(W * 0.035)
    pd.rounded_rectangle([6, 10, cw - 1, h - 1], radius=r, fill=(0, 0, 0, 90))  # shadow
    pd.rounded_rectangle([0, 0, cw - 7, h - 11], radius=r, fill=CREAM + (255,))
    pd.rectangle([0, r, int(W * 0.014), h - 11 - r], fill=MAROON + (255,))
    y = p
    tag = card.get("tag", "ข้อมูลจริง")
    tw = pd.textlength(tag, font=f_tag) + int(W * 0.04)
    pd.rounded_rectangle([p, y, p + tw, y + int(W * 0.05)], radius=int(W * 0.025), fill=MAROON + (255,))
    pd.text((p + tw / 2, y + int(W * 0.025)), tag, font=f_tag, fill=WHITE, anchor="mm")
    y += int(W * 0.075)
    for ln in title_l:
        pd.text((p, y), ln, font=f_title, fill=INK)
        y += lh_t
    for ln in big_l:
        pd.text((p, y - int(W * 0.01)), ln, font=f_big, fill=RED)
        y += lh_big
    for pi, ln in body_l:
        t_in = reveal[min(pi, len(reveal) - 1)] if reveal else 0.0
        k = ease((sec - t_in) / 0.3) if t_in > 0 else 1.0
        if k > 0:  # unrevealed paragraphs keep their space so the card never jumps
            pd.text((p, y), ln, font=f_body, fill=mix(CREAM, (0x3A, 0x3D, 0x48), k))
        y += lh_b
    for rw, ls, rh in zip(rows, row_ls, row_h):
        if rw.get("hl_at") is not None and sec >= rw["hl_at"]:
            k = ease((sec - rw["hl_at"]) / 0.3)
            pd.rounded_rectangle([p - int(W * 0.015), y + 2, cw - p + int(W * 0.005), y + rh - 2],
                                 radius=int(W * 0.015), fill=mix(CREAM, (0xF6, 0xDC, 0x8E), k) + (255,))
        pd.text((p, y + rh / 2), rw.get("big", ""), font=f_rowbig, fill=RED, anchor="lm")
        ty = y + rh / 2 - len(ls) * int(W * 0.045) / 2
        for ln in ls:
            pd.text((p + row_x, ty), ln, font=f_row, fill=INK)
            ty += int(W * 0.045)
        y += rh
    if bars:
        vmax = max(b.get("max", 100) for b in bars)
        grow = ease((sec - 0.35) / card.get("bar_time", 0.9), "linear" if card.get("bar_time") else "smooth")
        lab_w = int(W * 0.16) if any(b.get("label") for b in bars) else 0
        val_w = int(W * 0.11) if any(b.get("show_value", True) for b in bars) else 0
        for b in bars:
            yc = y + int(W * 0.04)
            pd.text((p, yc), b.get("label", ""), font=f_row, fill=INK, anchor="lm")
            x0, x1 = p + lab_w, cw - p - val_w
            pd.rounded_rectangle([x0, yc - int(W * 0.016), x1, yc + int(W * 0.016)], radius=int(W * 0.016),
                                 fill=(0xE4, 0xDC, 0xCC))
            xf = x0 + (x1 - x0) * b["value"] / vmax * grow
            if b["value"] > 0 and grow > 0.05:
                xf = max(xf, x0 + int(W * 0.032))  # small values still show a visible stub
                pd.rounded_rectangle([x0, yc - int(W * 0.016), xf, yc + int(W * 0.016)], radius=int(W * 0.016),
                                     fill=BAR_COLORS.get(b.get("color", "blue"), RED))
            if b.get("show_value", True):
                pd.text((cw - p, yc), f'{round(b["value"] * grow)}%', font=f_row, fill=INK, anchor="rm")
            y += int(W * 0.085)
    y += int(W * 0.02)
    pd.line([(p, y), (cw - p, y)], fill=(0xD8, 0xD0, 0xC0), width=2)
    y += int(W * 0.012)
    for ln in src_l:
        pd.text((p, y), ln, font=f_src, fill=(0x7A, 0x76, 0x6E))
        y += lh_s
    return panel, m


def card_frame(bg, card, W, H, sec):
    """Composite the card with a short slide-down + fade-in, as in the reference clips."""
    panel, m = card_panel(card, W, sec)
    k = ease(sec / 0.35)
    y0 = int(H * 0.11 - (1 - k) * W * 0.05)
    if k < 1:
        a = panel.getchannel("A").point(lambda v: int(v * k))
        panel.putalpha(a)
    fr = bg.copy()
    fr.paste(panel, (m, y0), panel)
    return fr


def load_shot_image(base, sid):
    p = find_asset(base, "shots", sid, [".png", ".jpg", ".jpeg", ".webp"]) if sid else None
    return Image.open(p).convert("RGB") if p else None


def tinted(img, tint):
    """tint = [r, g, b, strength 0..1] blended in 'soft light'-ish multiply."""
    r, g, b, k = tint
    layer = Image.new("RGB", img.size, (int(r), int(g), int(b)))
    from PIL import ImageChops
    return Image.blend(img, ImageChops.multiply(img, layer).point(lambda v: min(255, int(v * 1.35))), k)


def still_source(shot, W, H, base):
    """Return (image, is_real). Supports image_from (reuse another shot's still) and tint."""
    img = load_shot_image(base, shot["id"])
    if img is None and shot.get("image_from"):
        img = load_shot_image(base, shot["image_from"])
    if img is None:
        ph = placeholder(shot, W, H)
        return (tinted(ph, shot["tint"]) if shot.get("tint") else ph), False
    if shot.get("tint"):
        img = tinted(img, shot["tint"])
    return img, True


_SHADE = {}


def caption_shade(fr, W, H, strength):
    """Soft dark band behind the subtitle rows, for bright shots where yellow/white text loses contrast."""
    key = (W, H, strength)
    if key not in _SHADE:
        col = Image.new("L", (1, H), 0)
        top, mid, bot = 0.54 * H, 0.64 * H, 0.74 * H
        for y in range(H):
            if top < y < bot:
                k = 1 - abs(y - mid) / (mid - top if y < mid else bot - mid)
                col.putpixel((0, y), int(255 * strength * (3 * k * k - 2 * k * k * k)))
        _SHADE[key] = col.resize((W, H))
    return Image.composite(Image.new("RGB", (W, H), (8, 10, 18)), fr.convert("RGB"), _SHADE[key])


_EDGE = {}


def edge_glow(fr, W, H, color, strength):
    """Colour creeping in from the frame edges (e.g. maroon for danger), stronger than the global vignette."""
    key = (W, H, strength)
    if key not in _EDGE:
        sw, sh = 64, 114
        m = Image.new("L", (sw, sh), 0)
        for y in range(sh):
            for x in range(sw):
                r = math.hypot((x + 0.5) / sw * 2 - 1, (y + 0.5) / sh * 2 - 1) / math.sqrt(2)
                k = max(0.0, min(1.0, (r - 0.42) / 0.5))
                m.putpixel((x, y), int(255 * strength * k * k * (3 - 2 * k)))
        _EDGE[key] = m.resize((W, H), Image.BICUBIC)
    return Image.composite(Image.new("RGB", (W, H), rgba(color)[:3]), fr.convert("RGB"), _EDGE[key])


def font_for(o, W, default=0.05):
    face = {"bold": FONT_BOLD, "semi": FONT_SEMI, "med": FONT_MED}[o.get("font", "bold")]
    return ImageFont.truetype(face, max(8, int(W * o.get("size", default))))


def draw_clock(d, o, W, H, t):
    """Digital clock "HH:MM" in fixed-width digit cells; optional roll from "from" to "to" during roll=[a, b]."""
    def mins(s):
        hh, mm = s.split(":")
        return int(hh) * 60 + int(mm)
    a, b = o.get("roll", [0, 0])
    m0 = mins(o["from"])
    m1 = mins(o.get("to", o["from"]))
    rolling = a <= t < b and m0 != m1
    k = ease((t - a) / max(0.01, b - a)) if t >= a else 0.0
    v = round(m0 + (m1 - m0) * k)
    text = f"{v // 60 % 24:02d}:{v % 60:02d}"
    f = font_for(o, W, 0.13)
    cell = max(d.textlength(c, font=f) for c in "0123456789")
    colon = d.textlength(":", font=f)
    tw = cell * 4 + colon
    x, y = o["at"][0] * W, o["at"][1] * H
    fs = f.size
    if o.get("box", True):
        pw, ph = tw + fs * 0.7, fs * 1.25
        d.rounded_rectangle([x - pw / 2, y - ph / 2, x + pw / 2, y + ph / 2], radius=fs * 0.28,
                            fill=rgba(o.get("box_color", [10, 12, 20, 200])))
    col = rgba(o.get("roll_color", "yellow")) if rolling else rgba(o.get("color", "white"))
    cx = x - tw / 2
    for c in text:
        w = colon if c == ":" else cell
        d.text((cx + w / 2, y), c, font=f, fill=col, anchor="mm")
        cx += w


def draw_overlays(fr, shot, W, H, t=0.0):
    """Graphics AI image models can't do reliably: Thai name tags, dashed 'don't go' line, screen text, clocks.

    Every overlay may carry "t0"/"t1" (seconds from the shot start) to show it only in that window.
    """
    if shot.get("caption_shade"):
        s = shot["caption_shade"]
        fr = caption_shade(fr, W, H, 0.55 if s is True else float(s))
    ov = [o for o in (shot.get("overlays") or []) if o.get("t0", 0) <= t < o.get("t1", 1e9)]
    for o in ov:
        if o["type"] == "edge":
            fr = edge_glow(fr, W, H, o.get("color", "maroon"), o.get("strength", 0.6))
        elif o["type"] == "wash":
            # pulsing colour light (e.g. ambulance red/blue through a window), optionally limited to a box
            per = o.get("period", 0.7)
            cols = o.get("colors", ["red", "blue"])
            c = rgba(cols[int(t / per) % len(cols)])[:3]
            a = o.get("alpha", 0.3) * (0.5 - 0.5 * math.cos(2 * math.pi * ((t / per) % 1)))
            x0, y0, x1, y1 = o.get("box", [0, 0, 1, 1])
            box = (int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H))
            fr = fr.convert("RGB")
            region = fr.crop(box)
            rw, rh = region.size
            fe = max(1, int(min(rw, rh) * o.get("feather", 0.3)))  # soft edges, so it reads as light, not a box
            ramp = lambda i, n: min(1.0, (i + 0.5) / fe, (n - i - 0.5) / fe)
            mk = Image.new("L", (rw, 1))
            mk.putdata([int(255 * a * ramp(i, rw)) for i in range(rw)])
            mv = Image.new("L", (1, rh))
            mv.putdata([int(255 * ramp(i, rh)) for i in range(rh)])
            from PIL import ImageChops
            mask = ImageChops.multiply(mk.resize((rw, rh)), mv.resize((rw, rh)))
            fr.paste(Image.composite(Image.new("RGB", (rw, rh), c), region, mask), box[:2])
    ov = [o for o in ov if o["type"] not in ("edge", "wash")]
    if not ov:
        return fr
    fr = fr.convert("RGBA")
    layer = Image.new("RGBA", fr.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for o in ov:
        if o["type"] == "text":
            f = font_for(o, W)
            x, y = o["at"][0] * W, o["at"][1] * H
            if o.get("box"):
                l, tp, r, b = d.textbbox((x, y), o["text"], font=f, anchor=o.get("anchor", "mm"))
                pad = f.size * 0.35
                d.rounded_rectangle([l - pad, tp - pad, r + pad, b + pad], radius=f.size * 0.3,
                                    fill=rgba(o["box"] if o["box"] is not True else [10, 12, 20, 190]))
            d.text((x, y), o["text"], font=f, fill=rgba(o.get("color", "white")), anchor=o.get("anchor", "mm"))
        elif o["type"] == "clock":
            draw_clock(d, o, W, H, t)
        elif o["type"] == "rect":
            x0, y0, x1, y1 = o["box"]
            d.rounded_rectangle([x0 * W, y0 * H, x1 * W, y1 * H], radius=o.get("radius", 0.02) * W,
                                fill=rgba(o.get("color", "green")))
        elif o["type"] == "dot":
            x, y, r = o["at"][0] * W, o["at"][1] * H, o.get("r", 0.03) * W
            d.ellipse([x - r, y - r, x + r, y + r], fill=rgba(o.get("color", "red")))
        elif o["type"] == "tag":
            f = ImageFont.truetype(FONT_SEMI, int(W * 0.034))
            x, y = o["at"][0] * W, o["at"][1] * H
            tw = d.textlength(o["text"], font=f)
            # dot, gap and padding scale with W so the dot never overlaps the name at preview scale
            pad, dot, gap, ph = W * 0.022, W * 0.013, W * 0.012, W * 0.058
            pw = tw + 2 * pad + dot + gap
            pin = W * 0.006
            d.line([(x, y + ph / 2), (x, y + ph / 2 + W * 0.045)], fill=(255, 255, 255, 200), width=max(2, int(W * 0.003)))
            d.ellipse([x - pin, y + ph / 2 + W * 0.045 - pin, x + pin, y + ph / 2 + W * 0.045 + pin], fill=YELLOW + (255,))
            d.rounded_rectangle([x - pw / 2, y - ph / 2, x + pw / 2, y + ph / 2], radius=ph / 2,
                                fill=(250, 248, 240, 235))
            x0 = x - pw / 2 + pad
            d.ellipse([x0, y - dot / 2, x0 + dot, y + dot / 2], fill=YELLOW + (255,))
            d.text((x0 + dot + gap, y), o["text"], font=f, fill=INK, anchor="lm")
        elif o["type"] == "dashed_x":
            (x0, y0), (x1, y1) = [(a * W, b * H) for a, b in (o["from"], o["to"])]
            n = 18
            for i in range(0, n, 2):
                a, b = i / n, (i + 1) / n
                d.line([(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a), (x0 + (x1 - x0) * b, y0 + (y1 - y0) * b)],
                       fill=RED + (230,), width=int(W * 0.008))
            s = W * 0.035
            for dx in (-1, 1):
                d.line([(x1 - s, y1 - s * dx), (x1 + s, y1 + s * dx)], fill=RED + (255,), width=int(W * 0.012))
    return Image.alpha_composite(fr, layer).convert("RGB")


# ---------------------------------------------------------------- motion
MOVES = {
    #            zoom_from zoom_to  dx_from dx_to  dy_from dy_to   (dx/dy as fraction of free space, -1..1)
    "static":    (1.03, 1.03, 0, 0, 0, 0),
    "push_in":   (1.00, 1.10, 0, 0, 0, 0),
    "push_in_slow": (1.00, 1.05, 0, 0, 0, 0),
    "pull_out":  (1.10, 1.00, 0, 0, 0, 0),
    "pan_left":  (1.08, 1.08, 0.8, -0.8, 0, 0),
    "pan_right": (1.08, 1.08, -0.8, 0.8, 0, 0),
    "pan_up":    (1.08, 1.08, 0, 0, 0.8, -0.8),
    "pan_down":  (1.08, 1.08, 0, 0, -0.8, 0.8),
    "tilt_down_push": (1.02, 1.12, 0, 0, -0.6, 0.5),
    "shake":     (1.06, 1.06, 0, 0, 0, 0),
}


def frame_at(src, W, H, move, t, rng):
    zf, zt, dxf, dxt, dyf, dyt = MOVES.get(move, MOVES["static"])
    e = ease(t)
    z = zf + (zt - zf) * e
    # source rect that maps to output, on a "cover" basis
    s = max(W / src.width, H / src.height)  # output px per source px at zoom 1
    bw, bh = W / (s * z), H / (s * z)
    fx, fy = (src.width - bw) / 2, (src.height - bh) / 2
    cx = src.width / 2 + fx * (dxf + (dxt - dxf) * e)
    cy = src.height / 2 + fy * (dyf + (dyt - dyf) * e)
    if move == "shake":
        cx += rng.uniform(-1, 1) * bw * 0.006
        cy += rng.uniform(-1, 1) * bh * 0.006
    x0 = min(max(cx - bw / 2, 0), src.width - bw)
    y0 = min(max(cy - bh / 2, 0), src.height - bh)
    return src.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + bw, y0 + bh))


def clip_duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         check=True, capture_output=True, text=True).stdout.strip()
    return float(out)


def video_frames(path, W, H, n, fps, start=0.0, speed=1.0, fit=False):
    """Decode an image-to-video clip as cover-cropped RGB frames, hold last frame if short.

    Kling and similar tools generate 3-15 s clips, usually longer than a shot:
      start  -> skip this many seconds into the clip (pick the best part)
      speed  -> playback speed (2.0 = twice as fast)
      fit    -> compute the speed so the rest of the clip (after start) fills the shot exactly
    """
    if fit:
        speed = max(0.25, (clip_duration(path) - start) / (n / fps))
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start}", "-i", path, "-vf",
           f"setpts=PTS/{speed},fps={fps},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1",
           "-frames:v", str(n), "-an", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, check=True, capture_output=True).stdout
    size = W * H * 3
    frames = [Image.frombytes("RGB", (W, H), raw[i:i + size]) for i in range(0, len(raw) - size + 1, size)]
    if not frames:
        raise RuntimeError(f"no frames decoded from {path}")
    while len(frames) < n:
        frames.append(frames[-1])
    return frames


# ---------------------------------------------------------------- captions
def ass_time(t):
    t = max(0.0, t)
    h = int(t // 3600)
    m = int(t % 3600 // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def srt_time(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms % 3600000 // 60000:02d}:{ms % 60000 // 1000:02d},{ms % 1000:03d}"


def ass_color(rgb, alpha=0):
    r, g, b = rgb
    return f"&H{alpha:02X}{b:02X}{g:02X}{r:02X}"


def rounded_rect_path(w, h, r):
    k = 0.5523 * r
    return (f"m {r} 0 l {w - r} 0 b {w - r + k} 0 {w} {r - k} {w} {r} "
            f"l {w} {h - r} b {w} {h - r + k} {w - r + k} {h} {w - r} {h} "
            f"l {r} {h} b {r - k} {h} 0 {h - r + k} 0 {h - r} "
            f"l 0 {r} b 0 {r - k} {r - k} 0 {r} 0")


def build_ass(scene, W, H, with_en):
    # sizes matched to the reference clips (a ~21-glyph Thai line spans ~2/3 of the width)
    # libass sizes Kanit to its full ascent+descent: rendered glyphs are ~0.63x PIL's at the same size
    th_size = int(W * 0.095)
    en_size = int(W * 0.046)
    y_th = int(H * 0.625)
    y_en = y_th + int(th_size * 0.92)
    md = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    f_th = ImageFont.truetype(FONT_BOLD, int(th_size * LIBASS_SCALE))
    f_en = ImageFont.truetype(FONT_MED, int(en_size * LIBASS_SCALE))

    def fit(text, font, size, max_w):
        """Return (libass font size, rendered text width), shrinking long lines to max_w."""
        tw = md.textlength(text, font=font)
        return (size, tw) if tw <= max_w else (int(size * max_w / tw), max_w)
    shadow = ass_color((0, 0, 0), 0x60)
    styles = [
        f"Style: TH,Kanit,{th_size},{ass_color(WHITE)},{ass_color(WHITE)},{ass_color((10,12,20),0x70)},{shadow},-1,0,0,0,100,100,0,0,1,2.2,3,5,40,40,40,1",
        f"Style: EN,Kanit Medium,{en_size},{ass_color(WHITE)},{ass_color(WHITE)},{ass_color((10,12,20),0x60)},{shadow},0,0,0,0,100,100,0,0,1,1.6,2,5,40,40,40,1",
        f"Style: BOX,Kanit,{th_size},{ass_color(RED)},{ass_color(RED)},{ass_color(RED)},{ass_color((0,0,0),0x90)},0,0,0,0,100,100,0,0,1,0,4,7,0,0,0,1",
    ]
    ev = []
    fad = r"{\fad(140,140)}"
    for c in scene["captions"]:
        st, en = ass_time(c["start"]), ass_time(c["end"])
        txt = c["th"].replace("\n", r"\N")
        color = c.get("color", "white")
        limit = W * (0.80 if color == "red" else 0.90)
        fs, tw = fit(c["th"], f_th, th_size, limit)
        if color == "red":
            bw, bh = int(tw + fs * 0.9), int(fs * 1.45)
            ev.append(f"Dialogue: 1,{st},{en},BOX,,0,0,0,,{fad}{{\\an7\\pos({W // 2 - bw // 2},{y_th - bh // 2})\\p1}}"
                      + rounded_rect_path(bw, bh, int(fs * 0.28)) + "{\\p0}")
            ev.append(f"Dialogue: 2,{st},{en},TH,,0,0,0,,{fad}{{\\an5\\pos({W // 2},{y_th})\\fs{fs}\\bord0\\shad0}}{txt}")
        else:
            col = "" if color == "white" else f"\\1c&H{YELLOW[2]:02X}{YELLOW[1]:02X}{YELLOW[0]:02X}&"
            ev.append(f"Dialogue: 2,{st},{en},TH,,0,0,0,,{fad}{{\\an5\\pos({W // 2},{y_th})\\fs{fs}{col}}}{txt}")
        if with_en and c.get("en"):
            efs, _ = fit(c["en"], f_en, en_size, W * 0.90)
            ye = y_en + (int(fs * 0.12) if color == "red" else 0)
            ev.append(f"Dialogue: 2,{st},{en},EN,,0,0,0,,{fad}{{\\an5\\pos({W // 2},{ye})\\fs{efs}}}{c['en']}")
    head = ("[Script Info]\nScriptType: v4.00+\nWrapStyle: 2\nScaledBorderAndShadow: yes\n"
            f"PlayResX: {W}\nPlayResY: {H}\nYCbCr Matrix: TV.709\n\n[V4+ Styles]\n"
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
            "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
            "MarginR, MarginV, Encoding\n" + "\n".join(styles) +
            "\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    return head + "\n".join(ev) + "\n"


def write_srt(scene, path, key):
    rows = [c for c in scene["captions"] if c.get(key)]
    with open(path, "w", encoding="utf-8") as f:
        for i, c in enumerate(rows, 1):
            f.write(f"{i}\n{srt_time(c['start'])} --> {srt_time(c['end'])}\n{c[key]}\n\n")


# ---------------------------------------------------------------- main
def ff_path(p):
    """Quote a file path for an ffmpeg filter option, on Windows too (D:\\My Folder\\x.ass)."""
    p = os.path.abspath(p).replace("\\", "/").replace(":", r"\:").replace("'", r"'\''")
    return f"'{p}'"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scene")
    ap.add_argument("--out")
    ap.add_argument("--no-en", action="store_true", help="omit English subtitle line")
    ap.add_argument("--preview-scale", type=float, default=1.0, help="e.g. 0.5 for a fast 540x960 preview")
    ap.add_argument("--temp-audio", action="store_true", help="add a generated rain/drone bed if no audio is given")
    ap.add_argument("--crf", type=int, default=20)
    args = ap.parse_args()

    scene_path = os.path.abspath(args.scene)
    base = os.path.dirname(scene_path)
    scene = json.load(open(scene_path, encoding="utf-8"))
    fps = scene.get("fps", 30)
    W = int(scene.get("width", 1080) * args.preview_scale) // 2 * 2
    H = int(scene.get("height", 1920) * args.preview_scale) // 2 * 2
    out = os.path.abspath(args.out or os.path.join(base, "render", scene.get("output", "scene.mp4")))
    # side outputs (.ass, .srt, storyboard) go next to the video, so a test render elsewhere
    # never overwrites the scene's own render/ files
    render_dir = os.path.dirname(out)
    os.makedirs(render_dir, exist_ok=True)

    shots = scene["shots"]
    total = shots[-1]["end"]
    ass_path = os.path.join(render_dir, "captions.ass")
    with open(ass_path, "w", encoding="utf-8") as f:
        f.write(build_ass(scene, W, H, not args.no_en))
    write_srt(scene, os.path.join(render_dir, "subtitles_th.srt"), "th")
    write_srt(scene, os.path.join(render_dir, "subtitles_en.srt"), "en")

    # audio inputs
    audio_args, amix = [], None
    audio = scene.get("audio", {}) or {}
    # (path, volume, delay_seconds, max_seconds): whole-timeline tracks start at 0 and are never trimmed
    tracks = [(os.path.join(base, audio[k]), v, 0.0, None) for k, v in (("vo", 1.0), ("music", 0.35), ("sfx", 0.8))
              if audio.get(k) and os.path.exists(os.path.join(base, audio[k]))]
    # "vo_trim": 0.15 cuts each line at its caption end + 0.15 s (short fade), so an over-long take
    # can't spill into a scripted silence; leave it out to play every file in full
    vo_trim = audio.get("vo_trim")
    # per-line voice-over: vo_dir/<caption number>.mp3|wav|m4a is placed at that caption's start time
    if audio.get("vo_dir"):
        for i, c in enumerate(scene["captions"], 1):
            num = c.get("n", i)
            for ext in (".wav", ".mp3", ".m4a", ".ogg"):
                p = os.path.join(base, audio["vo_dir"], f"{num:02d}{ext}")
                if os.path.exists(p):
                    lim = None if vo_trim is None else c["end"] - c["start"] + float(vo_trim)
                    tracks.append((p, 1.0, c["start"], lim))
                    break
    for p, _, _, _ in tracks:
        audio_args += ["-i", p]
    if tracks:
        def trim(lim):
            return "" if lim is None else f"atrim=0:{lim:.3f},afade=t=out:st={max(0, lim - 0.06):.3f}:d=0.06,"
        ins = "".join(f"[{i + 1}:a]aformat=sample_rates=44100:channel_layouts=stereo,{trim(lim)}"
                      f"adelay={int(d * 1000)}:all=1,volume={v}[a{i}];"
                      for i, (_, v, d, lim) in enumerate(tracks))
        # "silence": [[45.2, 46.0], …] mutes the whole mix there, for the scripted dead-silent beats
        mute = "".join(f"volume=0:enable='between(t,{a},{b})'," for a, b in audio.get("silence", []))
        amix = ins + "".join(f"[a{i}]" for i in range(len(tracks))) + \
            f"amix=inputs={len(tracks)}:normalize=0,{mute}atrim=0:{total},apad=whole_dur={total}[aout]"
    elif args.temp_audio:
        audio_args += ["-f", "lavfi", "-t", f"{total}", "-i", "anoisesrc=color=pink:amplitude=0.25:r=44100",
                       "-f", "lavfi", "-t", f"{total}", "-i", "sine=frequency=55:sample_rate=44100"]
        amix = ("[1:a]highpass=f=400,lowpass=f=5000,volume=0.35[r];[2:a]volume=0.12,tremolo=f=0.2:d=0.6[d];"
                "[r][d]amix=inputs=2:normalize=0,afade=t=in:d=1.5,"
                f"afade=t=out:st={max(0, total - 2)}:d=2,pan=stereo|c0=c0|c1=c0[aout]")

    vf = (f"vignette=angle=PI/4.2,noise=alls=5:allf=t,eq=saturation=0.92,"
          f"ass={ff_path(ass_path)}:fontsdir={ff_path(FONT_DIR)},format=yuv420p")
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps),
           "-i", "-"] + audio_args
    if amix:
        cmd += ["-filter_complex", f"[0:v]{vf}[vout];{amix}", "-map", "[vout]", "-map", "[aout]",
                "-c:a", "aac", "-b:a", "160k"]
    else:
        cmd += ["-vf", vf]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", str(args.crf), "-movflags", "+faststart",
            "-t", f"{total}", out]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    rng = random.Random(7)
    thumbs, report = [], []
    black = Image.new("RGB", (W, H), (0, 0, 0))
    white = Image.new("RGB", (W, H), (255, 255, 255))
    for idx, shot in enumerate(shots):
        n = round(shot["end"] * fps) - round(shot["start"] * fps)
        clip = find_asset(base, "clips", shot["id"], [".mp4", ".mov", ".webm"])
        if shot.get("card"):
            bg = card_background(W, H, load_shot_image(base, shot.get("bg")))
            get = lambda i, bg=bg, card=shot["card"]: card_frame(bg, card, W, H, i / fps)
            kind = "card"
        elif clip:
            frames = video_frames(clip, W, H, n, fps, start=shot.get("clip_start", 0.0),
                                  speed=shot.get("clip_speed", 1.0), fit=shot.get("clip_fit") == "fit")
            if shot.get("tint"):
                frames = [tinted(f, shot["tint"]) for f in frames]
            get = lambda i, frames=frames: frames[i]
            kind = "clip"
        else:
            src, real = still_source(shot, W, H, base)
            src = cover(src, W, H) if src.width < W or src.height < H else src
            move = shot.get("move", "static")
            get = lambda i, src=src, move=move: frame_at(src, W, H, move, i / max(1, n - 1), rng)
            kind = "still" if real else "placeholder"
        report.append(f'{shot["id"]}: {kind}')
        trans = shot.get("transition", "cut")
        tn = int(fps * (0.5 if trans == "fade_black" else 0.18))
        hold = round((shot["freeze_at"] - shot["start"]) * fps) if shot.get("freeze_at") else n
        frozen = None
        for i in range(n):
            if i >= hold:  # freeze_at: hold one frame (a "shake" still would otherwise keep jittering)
                if frozen is None:
                    frozen = get(hold)
                base_fr = frozen
            else:
                base_fr = get(i)
            fr = draw_overlays(base_fr, shot, W, H, i / fps)
            if trans == "fade_black" and i < tn:
                fr = Image.blend(black, fr, i / tn)
            elif trans == "flash_white" and i < tn:
                fr = Image.blend(white, fr, i / tn)
            fo = shot.get("fade_out")
            if fo:
                # true = short fade (the shot's transition length); a number = fade over that many seconds
                fn = max(1, min(n, round(fo * fps))) if not isinstance(fo, bool) else tn
                if i >= n - fn:
                    fr = Image.blend(fr, black, (i - (n - fn) + 1) / fn)
            if i == n // 2:
                thumbs.append(fr.copy())
            enc.stdin.write(fr.tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        sys.exit("ffmpeg failed")

    # storyboard contact sheet (5 columns)
    tw, th = 216, 384
    cols = 5
    rows = math.ceil(len(thumbs) / cols)
    sheet = Image.new("RGB", (cols * tw, rows * (th + 34)), (12, 12, 16))
    sd = ImageDraw.Draw(sheet)
    lab = ImageFont.truetype(FONT_SEMI, 20)
    for i, t in enumerate(thumbs):
        x, y = (i % cols) * tw, (i // cols) * (th + 34)
        sheet.paste(t.resize((tw, th)), (x, y))
        s = shots[i]
        sd.text((x + 6, y + th + 6), f'{s["id"]}  {s["start"]:.1f}-{s["end"]:.1f}s', font=lab, fill=(230, 230, 230))
    sheet.save(os.path.join(render_dir, "storyboard.jpg"), quality=88)
    print("rendered", out, f"{W}x{H}", f"{total:.1f}s")
    print("sources:", ", ".join(report))


if __name__ == "__main__":
    main()

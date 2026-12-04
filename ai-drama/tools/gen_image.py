#!/usr/bin/env python3
"""gen_image.py — generate one image with Nano Banana (Gemini image models) via the Gemini API.

Auth: the environment's network secret injects the x-goog-api-key header for
generativelanguage.googleapis.com; if GEMINI_API_KEY is set it is sent instead.

  python3 gen_image.py --list
  python3 gen_image.py --prompt-file p.txt --ref refs/baitoey_sheet.png --ref refs/living_master.png \
      --aspect 9:16 --size 2K --out shots/S03.png
"""
import argparse
import base64
import json
import mimetypes
import os
import ssl
import sys
import urllib.error
import urllib.request

API = "https://generativelanguage.googleapis.com/v1beta"
DEFAULT_MODEL = "gemini-3-pro-image"  # Nano Banana Pro


def ctx():
    for p in (os.environ.get("SSL_CERT_FILE"), os.environ.get("REQUESTS_CA_BUNDLE"), "/root/.ccr/ca-bundle.crt"):
        if p and os.path.exists(p):
            return ssl.create_default_context(cafile=p)
    return ssl.create_default_context()


def call(method, path, body=None, timeout=300):
    headers = {"Content-Type": "application/json"}
    if os.environ.get("GEMINI_API_KEY"):
        headers["x-goog-api-key"] = os.environ["GEMINI_API_KEY"]
    req = urllib.request.Request(f"{API}/{path}", method=method, headers=headers,
                                 data=json.dumps(body).encode() if body is not None else None)
    try:
        with urllib.request.urlopen(req, context=ctx(), timeout=timeout) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode(errors='replace')[:800]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true", help="list image-capable models")
    ap.add_argument("--prompt")
    ap.add_argument("--prompt-file")
    ap.add_argument("--ref", action="append", default=[], help="reference image, in the order the prompt names them")
    ap.add_argument("--aspect", default="9:16")
    ap.add_argument("--size", default="2K", help="1K / 2K / 4K (Pro models)")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--out")
    a = ap.parse_args()

    if a.list:
        res = call("GET", "models?pageSize=200")
        for m in res.get("models", []):
            if "image" in m["name"]:
                print(m["name"].split("/")[-1], "-", m.get("displayName", ""))
        return

    prompt = a.prompt or open(a.prompt_file, encoding="utf-8").read()
    parts = [{"text": prompt}]
    for p in a.ref:
        mime = mimetypes.guess_type(p)[0] or "image/png"
        parts.append({"inline_data": {"mime_type": mime, "data": base64.b64encode(open(p, "rb").read()).decode()}})
    gen_cfg = {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": a.aspect}}
    if a.size:
        gen_cfg["imageConfig"]["imageSize"] = a.size
    res = call("POST", f"models/{a.model}:generateContent",
               {"contents": [{"role": "user", "parts": parts}], "generationConfig": gen_cfg})
    for cand in res.get("candidates", []):
        for part in cand.get("content", {}).get("parts", []):
            data = part.get("inlineData") or part.get("inline_data")
            if data:
                os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
                with open(a.out, "wb") as f:
                    f.write(base64.b64decode(data["data"]))
                print("saved", a.out)
                return
    sys.exit("no image in response: " + json.dumps(res)[:800])


if __name__ == "__main__":
    main()

"""ElevenLabs helpers shared by vo_eleven.py and review_clip.py.

Auth: if ELEVENLABS_API_KEY is set it is sent as the xi-api-key header. In the cloud environment the
network proxy injects the key instead, so nothing needs to be set there. Never put the key in a file.
"""
import json, os, uuid, urllib.request, urllib.error

API = "https://api.elevenlabs.io/v1"

# Series voices, chosen by the user. Stability 0.0 = "Creative" (needed for shouting).
VOICES = {
    "n": ("wwlSjZ6z5ZVMXPlwGV6Q", 0.5),   # narrator: Pikiir
    "b": ("0DvLL27RgqOF54UAnhGx", 0.5),   # Baitoey: Mira
    "m": ("tBiVUbaPjPf0J5lIPaQq", 0.5),   # Mom: Tatar
    "u": ("yq05eeRaHPMGuWTVpqeP", 0.0),   # Uncle Som: Tonce
    "c": ("gGniopyUj02biRpcsn7K", 0.5),   # scam caller (scene03): Mr.Phonradej
}


def _headers(extra=None):
    h = dict(extra or {})
    if os.environ.get("ELEVENLABS_API_KEY"):
        h["xi-api-key"] = os.environ["ELEVENLABS_API_KEY"]
    return h


def tts(speaker, text, out, speed=None):
    """Write an mp3 of `text` in the series voice for `speaker`. Raises on an empty or failed result."""
    vid, stability = VOICES[speaker]
    vs = {"stability": stability}
    if speed:
        vs["speed"] = speed
    body = {"text": text, "model_id": "eleven_v3", "language_code": "th", "voice_settings": vs}
    req = urllib.request.Request(f"{API}/text-to-speech/{vid}?output_format=mp3_44100_128",
                                 data=json.dumps(body).encode(),
                                 headers=_headers({"Content-Type": "application/json"}), method="POST")
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            data = r.read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"TTS HTTP {e.code}: {e.read()[:300].decode(errors='replace')}")
    if len(data) < 2000:
        raise RuntimeError("TTS returned empty audio (try removing '...' or adding a short sound word)")
    with open(out, "wb") as f:
        f.write(data)


def scribe(wav_path):
    """Speech-to-text of a whole track (Thai, word timestamps). Returns the list of word dicts."""
    boundary = uuid.uuid4().hex
    parts = []
    for k, v in (("model_id", "scribe_v1"), ("language_code", "th"), ("timestamps_granularity", "word")):
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    with open(wav_path, "rb") as f:
        audio = f.read()
    parts.append((f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="track.wav"\r\n'
                  f"Content-Type: audio/wav\r\n\r\n").encode() + audio + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    req = urllib.request.Request(f"{API}/speech-to-text", data=b"".join(parts), method="POST",
                                 headers=_headers({"Content-Type": f"multipart/form-data; boundary={boundary}"}))
    with urllib.request.urlopen(req, timeout=300) as r:
        res = json.load(r)
    return [w for w in res.get("words", []) if w.get("type") == "word"]

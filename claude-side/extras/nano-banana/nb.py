#!/usr/bin/env python3
"""Make pictures with Gemini's image model (Nano Banana Pro), from a prompt file and reference images.

Uses your own API key from the environment. Never prints, logs or saves the key.

  GEMINI_API_KEY        your key (Google AI Studio, or Vertex AI with GEMINI_BACKEND=vertex)
  GEMINI_BACKEND        "studio" (default) or "vertex"
  GEMINI_IMAGE_MODEL    model id (default gemini-3-pro-image)
  NB_PRICE_USD          your price per 1K/2K image, for the spend log (default 0.13; check Google's price page)
  NB_PRICE_4K_USD       your price per 4K image (default 0.24)
  NB_MAX_USD_PER_DAY    stop before going over this (default 5)
  NB_LEDGER             spend log (default ~/.agent-colleagues/nano-banana-ledger.json)

  python3 nb.py --prompt p.txt --out pics/name.png --ref layout.png --ref style.png --aspect 3:2 --size 2K --n 2

References go first, in the order given, then the prompt. Each of the N pictures is a separate, fresh call.
The prompt is saved beside each picture as <name>-<i>.prompt.txt so the next version starts from it.
"""
import argparse, base64, datetime, json, mimetypes, os, socket, tempfile, time, urllib.error, urllib.request

ap = argparse.ArgumentParser()
ap.add_argument("--prompt", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--ref", action="append", default=[]); ap.add_argument("--aspect", default="1:1")
ap.add_argument("--size", default="1K", choices=["1K", "2K", "4K"]); ap.add_argument("--n", type=int, default=1)
a = ap.parse_args()

key = os.environ.get("GEMINI_API_KEY") or SystemExit("Set GEMINI_API_KEY first.")
if isinstance(key, SystemExit):
    raise key
model = os.environ.get("GEMINI_IMAGE_MODEL", "gemini-3-pro-image")
url = (f"https://aiplatform.googleapis.com/v1/publishers/google/models/{model}:generateContent"
       if os.environ.get("GEMINI_BACKEND", "studio") == "vertex"
       else f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent")
price = float(os.environ.get("NB_PRICE_4K_USD", "0.24") if a.size == "4K" else os.environ.get("NB_PRICE_USD", "0.13")); cap = float(os.environ.get("NB_MAX_USD_PER_DAY", "5"))
ledger = os.path.expanduser(os.environ.get("NB_LEDGER", "~/.agent-colleagues/nano-banana-ledger.json"))
os.makedirs(os.path.dirname(ledger), exist_ok=True)
led = {}
if os.path.exists(ledger):
    with open(ledger) as f:
        led = json.load(f)


def save_ledger():
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(ledger), suffix=".tmp")
    with os.fdopen(fd, "w") as f:
        json.dump(led, f, indent=1)
    os.replace(tmp, ledger)
today = datetime.date.today().isoformat()

with open(a.prompt) as f:
    prompt = f.read()
parts = []
for r in a.ref:
    mt = mimetypes.guess_type(r)[0] or "image/png"
    with open(r, "rb") as f:
        parts.append({"inlineData": {"mimeType": mt, "data": base64.b64encode(f.read()).decode()}})
parts.append({"text": prompt})
body = {"contents": [{"role": "user", "parts": parts}],
        "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": a.aspect, "imageSize": a.size}}}

stem, ext = os.path.splitext(a.out)
os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
for i in range(1, a.n + 1):
    if led.get(today, 0) + price > cap:
        raise SystemExit(f"Stopping: today's image spend would pass ${cap:.2f} (ledger {ledger}).")
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers={"x-goog-api-key": key, "content-type": "application/json"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=300) as resp:
                out = json.load(resp); break
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 503) and attempt < 3:
                time.sleep(10 * (attempt + 1)); continue
            raise SystemExit(f"Gemini answered HTTP {e.code}: {e.read()[:300]!r}")
        except (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError) as e:
            if attempt < 3:
                time.sleep(10 * (attempt + 1)); continue
            raise SystemExit(f"Could not reach Gemini: {e}")
    led[today] = round(led.get(today, 0) + price, 4); save_ledger()
    imgs = [p["inlineData"] for c in out.get("candidates", []) for p in c.get("content", {}).get("parts", [])
            if str(p.get("inlineData", {}).get("mimeType", "")).startswith("image/")]
    if not imgs:
        print(f"{i}: no picture came back: {json.dumps(out)[:300]}"); continue
    real_ext = mimetypes.guess_extension(imgs[0]["mimeType"]) or ext
    if real_ext == ".jpe":
        real_ext = ".jpg"
    path = (f"{stem}-{i}" if a.n > 1 else stem) + real_ext
    if real_ext != ext:
        print(f"note: the model sent {imgs[0]['mimeType']}, saved as {real_ext}")
    with open(path, "wb") as f:
        f.write(base64.b64decode(imgs[0]["data"]))
    with open(os.path.splitext(path)[0] + ".prompt.txt", "w") as f:
        f.write(prompt)
    print(f"saved {path}  (about ${price:.2f}; today so far ${led[today]:.2f})")

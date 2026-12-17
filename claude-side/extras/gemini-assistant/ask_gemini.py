#!/usr/bin/env python3
"""Ask Gemini a question with Google Search grounding, in a conversation you can follow up.

Uses your own API key from the environment. Never prints, logs or saves the key.

  GEMINI_API_KEY     your key (Google AI Studio, or a Vertex AI key with GEMINI_BACKEND=vertex)
  GEMINI_BACKEND     "studio" (default, generativelanguage.googleapis.com) or "vertex" (aiplatform.googleapis.com)
  GEMINI_MODEL       model id (default gemini-3.5-flash)
  GEMINI_MAX_CALLS   most calls per day across all chats (default 100), counted in the ledger file
  GEMINI_LEDGER      ledger path (default ~/.agent-colleagues/gemini-ledger.json)

Command line (one question, new chat each time):
  python3 ask_gemini.py "first public release of the Rust programming language"
  python3 ask_gemini.py --chat chat.json "who announced it?"   # follow-up, saved in chat.json

Python:
  from ask_gemini import Chat
  c = Chat()
  r = c.ask("first public release of the Rust programming language"); print(r["text"], r["sources"])
  r = c.ask("who announced it?")
  c.save("chat.json")
"""
import datetime, json, os, socket, sys, tempfile, time, urllib.error, urllib.request

SYSTEM = ("You are a careful research assistant. Use Google Search. Report only what a page says, "
          "with its URL, title and the exact quoted sentence. Label each source (paper, official, "
          "company, news, blog, forum, video). Say 'not found' rather than guess. "
          "Run at most 4 searches.")


def _endpoint(model):
    if os.environ.get("GEMINI_BACKEND", "studio") == "vertex":
        return f"https://aiplatform.googleapis.com/v1/publishers/google/models/{model}:generateContent"
    return f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def _ledger_path():
    return os.path.expanduser(os.environ.get("GEMINI_LEDGER", "~/.agent-colleagues/gemini-ledger.json"))


def _save_json(path, data):
    """Write atomically: a crash mid-write never leaves a broken ledger."""
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path) or ".", suffix=".tmp")
    with os.fdopen(fd, "w") as f:
        json.dump(data, f, indent=1)
    os.replace(tmp, path)


def _count_call():
    """Stop before the call if today's cap is reached; otherwise count it."""
    path, today = _ledger_path(), datetime.date.today().isoformat()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    led = {}
    if os.path.exists(path):
        with open(path) as f:
            led = json.load(f)
    cap = int(os.environ.get("GEMINI_MAX_CALLS", "100"))
    if led.get(today, 0) >= cap:
        raise SystemExit(f"Daily cap of {cap} Gemini calls reached (ledger {path}). Raise GEMINI_MAX_CALLS on purpose if needed.")
    led[today] = led.get(today, 0) + 1
    _save_json(path, led)


def call(contents, system=SYSTEM, grounded=True, model=None, extra=None):
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise SystemExit("Set GEMINI_API_KEY first (it is never printed or saved).")
    model = model or os.environ.get("GEMINI_MODEL", "gemini-3.5-flash")
    body = {"contents": contents}
    if system:
        body["systemInstruction"] = {"parts": [{"text": system}]}
    if grounded:
        body["tools"] = [{"googleSearch": {}}]
    body.update(extra or {})
    _count_call()
    req = urllib.request.Request(_endpoint(model), data=json.dumps(body).encode(),
                                 headers={"x-goog-api-key": key, "content-type": "application/json"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 503) and attempt < 3:
                time.sleep(5 * (attempt + 1)); continue
            raise SystemExit(f"Gemini answered HTTP {e.code}: {e.read()[:300]!r}")
        except (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError) as e:
            if attempt < 3:
                time.sleep(5 * (attempt + 1)); continue
            raise SystemExit(f"Could not reach Gemini: {e}")


def _parse(resp):
    cand = (resp.get("candidates") or [{}])[0]
    parts = cand.get("content", {}).get("parts", [])
    text = "".join(p.get("text", "") for p in parts)
    gm = cand.get("groundingMetadata", {})
    sources = [{"title": c.get("web", {}).get("title", ""), "uri": c.get("web", {}).get("uri", "")}
               for c in gm.get("groundingChunks", [])]
    return {"text": text, "sources": sources, "queries": gm.get("webSearchQueries", []),
            "usage": resp.get("usageMetadata", {}), "content": cand.get("content")}


class Chat:
    """A multi-turn grounded conversation: short questions, then follow-ups."""

    def __init__(self, system=SYSTEM, model=None):
        self.system, self.model, self.turns, self.log = system, model, [], []

    def ask(self, question):
        self.turns.append({"role": "user", "parts": [{"text": question}]})
        r = _parse(call(self.turns, self.system, True, self.model))
        self.turns.append(r.pop("content") or {"role": "model", "parts": [{"text": r["text"]}]})
        self.log.append({"q": question, **r})
        return r

    def save(self, path):
        _save_json(path, {"system": self.system, "turns": self.turns, "log": self.log})

    @classmethod
    def load(cls, path):
        with open(path) as f:
            d = json.load(f)
        c = cls(d["system"]); c.turns, c.log = d["turns"], d["log"]; return c


if __name__ == "__main__":
    args, path = sys.argv[1:], None
    if "--chat" in args:
        i = args.index("--chat")
        if i + 1 >= len(args):
            raise SystemExit("--chat needs a file name, for example --chat chat.json")
        path = args[i + 1]
        args = args[:i] + args[i + 2:]
    if not args:
        raise SystemExit(__doc__)
    chat = Chat.load(path) if path and os.path.exists(path) else Chat()
    r = chat.ask(" ".join(args))
    print(r["text"].strip())
    print("\nGrounded sources (open each one yourself before citing):")
    for s in r["sources"]:
        print(" -", s["title"], s["uri"])
    if path:
        chat.save(path)

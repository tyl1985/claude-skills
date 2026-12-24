#!/usr/bin/env python
"""Collect post hrefs from an Instagram profile grid via CDP (port 9222).
Usage: python ig_grid.py <profile> [--out grid.json] [--max-scrolls 60]
Newest-first order. Prints JSON {profile, hrefs:[...]} and writes --out.
"""
import argparse, json, sys, time, urllib.request
import websocket

CDP = "http://127.0.0.1:9222"

SELECTOR = 'a[href*="/p/"], a[href*="/reel/"]'

def ws():
    ver = json.loads(urllib.request.urlopen(CDP + "/json/version", timeout=5).read())
    return websocket.create_connection(ver["webSocketDebuggerUrl"], timeout=30, max_size=None)

class CDPClient:
    def __init__(self):
        self.ws = ws(); self.id = 0
    def send(self, method, params=None, session_id=None):
        self.id += 1; mid = self.id
        msg = {"id": mid, "method": method, "params": params or {}}
        if session_id: msg["sessionId"] = session_id
        self.ws.send(json.dumps(msg))
        while True:
            r = json.loads(self.ws.recv())
            if r.get("id") == mid:
                if "error" in r: raise RuntimeError(r["error"])
                return r.get("result", {})
    def evaluate(self, expr, session_id):
        r = self.send("Runtime.evaluate", {"expression": expr, "returnByValue": True, "awaitPromise": True}, session_id)
        if r.get("exceptionDetails"):
            raise RuntimeError(r["exceptionDetails"].get("text", "JS error") + ": " + str(r["exceptionDetails"].get("exception", {}))[:200])
        return r.get("result", {}).get("value")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("profile")
    ap.add_argument("--out", default="grid.json")
    ap.add_argument("--max-scrolls", type=int, default=60)
    a = ap.parse_args()

    c = CDPClient()
    tgt = c.send("Target.createTarget", {"url": f"https://www.instagram.com/{a.profile}/"})
    tid = tgt["targetId"]
    sid = c.send("Target.attachToTarget", {"targetId": tid, "flatten": True})["sessionId"]
    time.sleep(6)

    prev = -1
    for i in range(a.max_scrolls):
        n = c.evaluate(f"document.querySelectorAll('{SELECTOR}').length", sid)
        if n is not None and n == prev and i > 3:
            break
        prev = n
        c.evaluate("window.scrollBy(0, document.body.scrollHeight)", sid)
        time.sleep(2.5)

    hrefs = c.evaluate(
        'JSON.stringify([...new Set([...document.querySelectorAll(' + "'" + SELECTOR + "'" + ')]'
        '.map(a => a.getAttribute("href")))])', sid)
    hrefs = json.loads(hrefs) if hrefs else []
    c.send("Target.closeTarget", {"targetId": tid})

    out = {"profile": a.profile, "hrefs": hrefs}
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({"profile": a.profile, "count": len(hrefs), "out": a.out}))

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)
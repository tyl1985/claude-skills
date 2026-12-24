#!/usr/bin/env python
"""Extract full-res image URLs + dates from IG posts and download them via CDP (port 9222).
Usage: python ig_final2.py grid.json --outdir <dir> [--cap 12] [--retries 2]
Reads {hrefs:[...]} (newest-first). Names files <YYYY-MM-DD>_<n>.<ext>.
"""
import argparse, json, os, re, sys, time, urllib.request
import websocket

CDP = "http://127.0.0.1:9222"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"

def ws():
    ver = json.loads(urllib.request.urlopen(CDP + "/json/version", timeout=5).read())
    return websocket.create_connection(ver["webSocketDebuggerUrl"], timeout=45, max_size=None)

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
        return r.get("result", {}).get("value")

JS_BLOB = """(() => {
  let best = '';
  for (const s of document.querySelectorAll('script')) {
    const t = s.textContent || '';
    if (t.includes('taken_at') && t.length > best.length) best = t;
  }
  return best;
})()"""

def parse_images(blob):
    """Return [(url, width)] max-width candidate per carousel item."""
    items = []
    for block in re.finditer(r'"image_versions2":\{"candidates":\[(.*?)\]', blob, re.S):
        for chunk in block.group(1).split('},{'):
            u = re.search(r'"url":"(.*?)"', chunk)
            w = re.search(r'"width":(\d+)', chunk)
            if u:
                items.append((u.group(1).encode().decode('unicode_escape'), int(w.group(1)) if w else 0))
    # keep max width per unique filename base
    best = {}
    for url, w in items:
        key = url.split('?')[0].rsplit('/', 1)[-1]
        if key not in best or w > best[key][1]:
            best[key] = (url, w)
    return [v[0] for v in best.values()]

def download(url, path):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": "https://www.instagram.com/"})
    data = urllib.request.urlopen(req, timeout=30).read()
    with open(path, 'wb') as f:
        f.write(data)
    return len(data)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("grid")
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--cap", type=int, default=12)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)

    hrefs = json.load(open(a.grid, encoding='utf-8'))["hrefs"][:a.cap]
    c = CDPClient()
    tgt = c.send("Target.createTarget", {"url": "about:blank"})
    tid = tgt["targetId"]
    sid = c.send("Target.attachToTarget", {"targetId": tid, "flatten": True})["sessionId"]

    saved, seen = 0, set()
    for href in hrefs:
        url = href if href.startswith('http') else 'https://www.instagram.com' + href
        try:
            c.send("Page.navigate", {"url": url}, sid)
            time.sleep(4)
            blob = c.evaluate(JS_BLOB, sid) or ''
            m = re.search(r'"taken_at":(\d+)', blob)
            date = time.strftime('%Y-%m-%d', time.gmtime(int(m.group(1)))) if m else 'unknown'
            imgs = parse_images(blob)
            if not imgs:
                print(f"SKIP {href} (no images found)")
                continue
            for i, u in enumerate(imgs[:12], 1):
                ext = u.split('?')[0].rsplit('.', 1)[-1].lower()[:4] or 'jpg'
                name = f"{date}_{i}.{ext}"
                if name in seen: continue
                seen.add(name)
                size = download(u, os.path.join(a.outdir, name))
                saved += 1
                print(f"OK {name} ({size//1024} KB)")
        except Exception as e:
            print(f"ERR {href}: {e}", file=sys.stderr)
            try:
                c = CDPClient()
                tgt = c.send("Target.createTarget", {"url": "about:blank"})
                sid = c.send("Target.attachToTarget", {"targetId": tgt["targetId"], "flatten": True})["sessionId"]
            except Exception:
                pass
    c.send("Target.closeTarget", {"targetId": tid})
    print(f"DONE: {saved} images -> {a.outdir}")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

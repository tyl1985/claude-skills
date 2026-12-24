#!/usr/bin/env python
"""Extract full-res image URLs + dates from IG posts and download them via CDP (port 9222).

Single-tab design: one tab sits on instagram.com; each post is fetched in-page via
fetch() (same-origin, cookies included) and parsed from the returned HTML. No
per-post navigation, no extra tabs.

Usage: python ig_final2.py grid.json --outdir <dir> [--cap 12]
Reads {hrefs:[...]} (newest-first). Names files <YYYY-MM-DD>_<post#>_<n>.<ext>.
Images only: video-only posts have no image_versions2 block and are skipped.
"""
import argparse, json, os, re, sys, time, urllib.request
import websocket

CDP = "http://127.0.0.1:9222"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"

def ws():
    ver = json.loads(urllib.request.urlopen(CDP + "/json/version", timeout=5).read())
    return websocket.create_connection(ver["webSocketDebuggerUrl"], timeout=60, max_size=None)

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
    def evaluate(self, expr, session_id, await_promise=True):
        r = self.send("Runtime.evaluate", {"expression": expr, "returnByValue": True, "awaitPromise": await_promise}, session_id)
        if r.get("exceptionDetails"):
            raise RuntimeError(str(r["exceptionDetails"])[:200])
        return r.get("result", {}).get("value")

def clean_url(raw):
    """JSON-escaped candidate url -> fetchable https url."""
    u = raw.encode().decode("unicode_escape", errors="replace")
    u = u.replace("\\/", "/")
    if u.startswith("//"):
        u = "https:" + u
    return u

def parse_images(html):
    """Return [url,...] max-width candidate per carousel item. Videos have no
    image_versions2 block, so they drop out naturally."""
    items = []
    for block in re.finditer(r'"image_versions2":\{"candidates":\[(.*?)\]', html, re.S):
        for chunk in block.group(1).split("},{"):
            u = re.search(r'"url":"(.*?)"', chunk)
            w = re.search(r'"width":(\d+)', chunk)
            if u:
                items.append((clean_url(u.group(1)), int(w.group(1)) if w else 0))
    best = {}
    for url, w in items:
        key = url.split("?")[0].rsplit("/", 1)[-1]
        if key not in best or w > best[key][1]:
            best[key] = (url, w)
    return [v[0] for v in best.values()]

def download(url, path):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": "https://www.instagram.com/"})
    data = urllib.request.urlopen(req, timeout=30).read()
    with open(path, "wb") as f:
        f.write(data)
    return len(data)

FETCH_JS = """(() => { let best = ''; for (const s of document.querySelectorAll('script')) { const t = s.textContent || ''; if (t.includes('taken_at') && t.length > best.length) best = t; } return best; })()"""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("grid")
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--cap", type=int, default=12)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)

    hrefs = json.load(open(a.grid, encoding="utf-8"))["hrefs"][:a.cap]
    c = CDPClient()
    tgt = c.send("Target.createTarget", {"url": "https://www.instagram.com/"})
    tid = tgt["targetId"]
    sid = c.send("Target.attachToTarget", {"targetId": tid, "flatten": True})["sessionId"]
    time.sleep(5)

    saved, skipped = 0, 0
    for pi, href in enumerate(hrefs, 1):
        try:
            url = href if href.startswith("http") else "https://www.instagram.com" + href
            c.send("Page.navigate", {"url": url}, sid)
            time.sleep(5)
            html = c.evaluate(FETCH_JS, sid) or ""
            if not html or len(html) < 200:
                print(f"SKIP {href} (empty blob)")
                skipped += 1
                continue
            m = re.search(r'"taken_at":(\d+)', html)
            date = time.strftime("%Y-%m-%d", time.gmtime(int(m.group(1)))) if m else "unknown"
            imgs = parse_images(html)
            if not imgs:
                print(f"SKIP {href} (video-only / no images)")
                skipped += 1
                continue
            for i, u in enumerate(imgs[:12], 1):
                ext = u.split("?")[0].rsplit(".", 1)[-1].lower()[:4] or "jpg"
                name = f"{date}_{pi:03d}_{i}.{ext}"
                size = download(u, os.path.join(a.outdir, name))
                saved += 1
                print(f"OK {name} ({size//1024} KB)")
            time.sleep(1.0)
        except Exception as e:
            print(f"ERR {href}: {e}", file=sys.stderr)
    c.send("Target.closeTarget", {"targetId": tid})
    print(f"DONE: {saved} images, {skipped} skipped -> {a.outdir}")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)
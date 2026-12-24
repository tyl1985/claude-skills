---
name: instagram-image-grab
description: "Grab Instagram post images via the Agent Reach browser CDP."
metadata:
  version: "1.2"
---

# Instagram image grab (Agent Reach browser)

Download full-resolution images from an Instagram profile's posts, using the Agent Reach dedicated browser (logged-in session) over CDP on port 9222.

## When to use

User wants IMAGES (not text/captions) from IG posts: "grab the images from <profile>", past-month images, carousel photos. `agent-reach instagram posts` returns text only — images need this route.

## Prerequisites

1. `agent-reach` CLI installed; instagram channel added: `agent-reach add instagram`.
2. User logged in: `agent-reach login instagram` — they log in themselves in the opened window. Never type credentials.
3. Browser awake with CDP on 9222: `agent-reach browser setup`, then check `curl -s http://127.0.0.1:9222/json/version`. The browser idle-closes after ~10 min; any agent-reach command or `browser setup` revives it. A dead 9222 mid-run is the usual crash cause — reconnect and resume.
4. `websocket-client` installed: `python -m pip install websocket-client`.

## Workflow

Scripts bundled in this skill: `scripts/ig_grid.py` (profile grid → post hrefs) and `scripts/ig_final2.py` (per-post extract + download). Run them with `python` from the terminal (they connect to CDP 9222 directly).

1. **Grid**: `python scripts/ig_grid.py <profile> --out grid.json`. Opens `instagram.com/<profile>/`, scrolls until `a[href*="/p/"], a[href*="/reel/"]` count stops growing. Order is newest-first.
2. **Dates**: the profile page carries NO taken_at data. Each post page's embedded script blob has `"taken_at":<epoch>`. Cross-check with the DOM `<time datetime>` element (first time element = post date; later ones are comments).
3. **Images**: per post, grab the largest `<script>` blob containing `taken_at`, parse:
   - finditer `"image_versions2":{"candidates":\[(.*?)]` — one block per carousel item
   - split block on `},{`, per item pull `"url"` and `"width"` SEPARATELY (width does not always follow url; a combined regex silently yields 1-12 KB thumbnails)
   - keep max-width candidate per item, dedupe by filename, cap ~12
4. **Download**: `python scripts/ig_final2.py grid.json --outdir <dir> [--cap 12]`. One tab, navigated post-by-post (no per-post tabs). urllib with UA + `Referer: https://www.instagram.com/`; CDN URLs (fbcdn.net / scontent) work cookieless. Files named `<YYYY-MM-DD>_<post#>_<n>.<ext>`.

## Pitfalls

- `document.querySelector('article img')` returns nothing on current IG post pages — no `<article>` element. Use the blob route.
- `fetch(postUrl)` returns only the app shell (~730 KB, no post data) — IG loads post JSON via JS. Navigate the tab to the post and read the rendered `<script>` blob instead.
- Candidate URLs are JSON-escaped (`https:\/\/scontent...`): unescape `\/` → `/` before downloading, or urllib fails with "no host given". Add `https:` prefix for protocol-relative URLs.
- Windows: `/tmp/...` paths land in `C:\tmp\`. Pass Windows-style paths to scripts.
- Websocket drops mid-run when the browser closes: scripts wrap each post in reconnect (re-fetch `/json/version`, reconnect, retry). If 9222 is fully dead, run `agent-reach browser setup` and resume.
- Profile says 85 posts but grid may load fewer; grid order newest-first means the top href is the newest post — one post's date settles "does month X have anything".
- Login wall on profile pages: ask the user to run `agent-reach login instagram` and log in; don't guess credentials.
- Verify output: spot-check one image; 1-12 KB files = thumbnail bug.
- No rate limiting between post pages — add a sleep if IG starts checkpointing on big grids.

## CDP basics

`GET http://127.0.0.1:9222/json/version` → `webSocketDebuggerUrl`; connect (websocket-client), then `Target.createTarget` → `Target.attachToTarget(flatten=True)` → use returned `sessionId` on `Runtime.evaluate` / `Page.navigate`. Close tab with `Target.closeTarget`.
---
name: instagram-image-grab
description: "Grab Instagram post images via the Agent Reach browser CDP."
metadata:
  version: "1.0"
---

# Instagram image grab (Agent Reach browser)

Download full-resolution images from an Instagram profile's posts, using the Agent Reach dedicated browser (logged-in session) over CDP.

## When to use

User wants images (not text) from IG posts: "grab the images from <profile>", past-month images, carousel photos. Agent Reach's `instagram posts` action returns text only — images need this route.

## Prerequisites

1. `agent-reach add instagram` done; user logged in (`agent-reach login instagram`, they log in themselves in the window).
2. Browser awake with CDP on port 9222: `agent-reach browser setup` then `curl -s http://127.0.0.1:9222/json/version`. The browser idle-closes after 10 min; any agent-reach command or browser setup revives it. A dead 9222 mid-run is the usual crash cause — reconnect and resume.

## Workflow

Scripts live in scratch: `ig_grid.py` (profile grid), `ig_final2.py` (per-post extract + download). Working versions of both are the template.

1. **Grid**: open `instagram.com/<profile>/` in a CDP tab, scroll to bottom until `a[href*="/p/"], a[href*="/reel/"]` count stops growing. Order is newest-first. Save hrefs.
2. **Dates**: the profile page carries NO taken_at data. Open each post page; the embedded script blob has `"taken_at":<epoch>`. Cross-check with the DOM `<time datetime>` element (first time element = post date; later ones are comments).
3. **Images**: per post, grab the largest `<script>` blob containing `taken_at`, parse in Python:
   - finditer `"image_versions2":{"candidates":[(.*?)]` — one block per carousel item
   - split block on `},{`, per item pull `"url"` and `"width"` SEPARATELY (width does not always follow url; a combined regex silently yields thumbnails of 1-12 KB)
   - keep max-width candidate per item, dedupe by filename, cap ~12
4. **Download**: urllib with UA + `Referer: https://www.instagram.com/`; CDN URLs (fbcdn.net / scontent) work cookieless. Name files `<YYYY-MM-DD>_<n>.<ext>`.

## Pitfalls

- `document.querySelector('article img')` returns nothing on current IG post pages — no `<article>` element. Use the blob route.
- Python on Windows: `/tmp/...` paths land in `C:\tmp\`. Pass Windows-style paths to scripts.
- Websocket drops mid-run when the browser closes: wrap each post in reconnect (re-fetch `/json/version`, reconnect, retry).
- Profile says 85 posts but grid may load fewer; grid order newest-first means the top href is the newest post — one post's date settles "does month X have anything".
- Verify output: spot-check one image with vision_analyze; 1-12 KB files = thumbnail bug.

## CDP basics

`GET /json/version` → `webSocketDebuggerUrl`; connect, then `Target.createTarget` → `Target.attachToTarget(flatten=True)` → use returned `sessionId` on `Runtime.evaluate`. Close tab with `Target.closeTarget`.

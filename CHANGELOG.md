# Changelog

Version history per skill. Latest version of each skill is listed first.

## instagram-image-grab

### v1.2 (2026-12-24)

Fixes from a live run against `@weitinggg___` (56 posts → 197 full-res images, 62 MB, zero errors):

- **Tab explosion fixed**: the error-reconnect path created a new browser tab per failure and never closed them (57 orphaned tabs after one failed run). Now a single tab, navigated post-by-post.
- **Download bug fixed**: candidate URLs are JSON-escaped (`https:\/\/scontent...`). The old decode left the backslashes, so urllib failed every download with "no host given". Now `\/` is unescaped to `/`, with an `https:` fallback for protocol-relative URLs.
- **Extraction route changed**: `fetch(postUrl)` returns only the ~730 KB app shell — Instagram no longer embeds post data in raw HTML. The tab now navigates to each post and reads the rendered `<script>` blob containing `taken_at` / `image_versions2`.
- **Grid selector fixed**: `ig_grid.py` built its JS selector with `\'` inside a double-quoted Python string, which collapsed to bare quotes and threw `ReferenceError` — every evaluate returned nothing and the grid silently came back empty. Selectors now use double quotes inside the JS.
- **Filename collisions fixed**: two posts on the same day produced identical `<date>_<n>` names and the second was silently skipped. Names are now `<YYYY-MM-DD>_<post#>_<n>.<ext>`.
- **Rate limiting**: 1 s sleep between posts to reduce checkpoint risk on large grids.
- SKILL.md: documented the app-shell fetch pitfall, the escaped-URL pitfall, and the single-tab workflow.

### v1.1 (2026-12-24)

- Bundled `scripts/ig_grid.py` and `scripts/ig_final2.py` in the repo (they previously lived in ephemeral agent scratch and were lost).
- Fixed the `image_versions2` candidates regex (unescaped `[` broke parsing).
- Added pitfalls: login wall handling (user runs `agent-reach login instagram`), rate-limit note, grid-loads-fewer-than-total note.
- Documented direct script usage commands in the workflow.

### v1.0 (initial)

- Original skill: CDP-on-9222 workflow via the Agent Reach logged-in browser — profile grid scroll → per-post `taken_at` + `image_versions2` blob parse → max-width candidate per carousel item → cookieless CDN download named by date.
# Requesit daily YouTube Short — runbook

Every weekday (Mon–Fri) one new 15-second Short is made and published on the Requesit YouTube channel at 17:30 (Europe/Amsterdam) via Metricool.

## Steps for each run
1. Read `tips-log.md`. Pick a NEW topic that is not in the log (rotate themes: website conversion, webshop/Shopify, local SEO & Google, social media, e-mail marketing, speed & mobile, trust & reviews, online advertising basics).
2. Write `specs/<YYYY-MM-DD>-<slug>.json` (same shape as `specs/2026-12-01-website-fouten.json`):
   - Language: Dutch, aimed at small business owners. Short punchy lines.
   - `hook` (problem/question), 3 `points` (each: tag like "Tip 1"/"Fout 1", title + orange `accent` word, one-sentence `body`, a `visual`), `cta` (always the free website scan → requesit.nl).
   - Visual types: `button` {label}, `counter` {from,to,unit,decimals}, `phone` {side} (body text goes in `side`), `checklist` {items: max 4 short}, `bars` {before,after,labelBefore,labelAfter}. Use at least 2 different types per video.
   - Text length limits: hook title+accent ≤ 45 chars, point title+accent ≤ 30 chars, body ≤ 90 chars, checklist items ≤ 26 chars.
   - No invented statistics in the text. Numbers in visuals are illustrative examples only.
   - `youtube`: title ≤ 70 chars ending in `#shorts`, description with the requesit.nl scan line + 5 hashtags, 5 tags.
3. Preview: `python3 tools/make_short.py specs/<file>.json --preview`, then look at `/tmp/preview.jpg`. Fix overflowing or clipped text and re-preview.
4. Render: `python3 tools/make_short.py specs/<file>.json` → `videos/<name>.mp4` (with generated music).
5. Append a line to `tips-log.md`: `- <date> — <slug> — <youtube title>`.
6. Commit everything and push to `main`.
7. Schedule in Metricool (blogId `8487346`, YouTube only): media = `https://raw.githubusercontent.com/SebahattinDemirbilek/Requesit-shorts/main/videos/<name>.mp4`, date today 17:30 Europe/Amsterdam, `youtubeData`: type `short`, privacy `public`, madeForKids false, category `SCIENCE_TECHNOLOGY`, title/tags from the spec; post text = the description.
8. If Metricool refuses (e.g. free plan limit of 20 posts/month reached) do not retry: report it.

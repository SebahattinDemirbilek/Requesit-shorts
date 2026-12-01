# Requesit daily YouTube Short — runbook

Every weekday (Mon–Fri) one new 15-second Short is made and published on the Requesit YouTube channel at 17:30 (Europe/Amsterdam) via Metricool.

## Steps for each run
1. Read `tips-log.md`. Pick a NEW topic that is not in the log. Rotate themes: Shopify tips & tricks, WordPress/website tips, webshop tips, handy IT & computer tricks (shortcuts, Windows/Mac, browser), Microsoft 365 & Outlook, security (passwords, 2FA, phishing, back-ups), Google (Search Console, Business Profile, Analytics), domains/hosting/e-mail (DNS, SPF/DKIM), speed & mobile, handy free tools, AI tools for small businesses.
2. Write `specs/<YYYY-MM-DD>-<slug>.json` (same shape as `specs/example-tips-en.json`):
   - **Content style: pure tips & tricks, NOT sales.** Teach something concrete and useful the viewer can do themselves today (a setting, a shortcut, a feature, a step-by-step). Every tip must be factually correct and current — only use features/menu names you are sure of. No selling Requesit's services, no "free scan".
   - Language: **English** (international audience), aimed at small business owners and non-technical people. Short punchy lines. Use English menu/feature names. Add `"lang": "en"` to the spec.
   - `hook` (a curiosity hook, e.g. "This Shopify trick saves you hours"), 3 `points` (tag "Tip 1"/"Step 1", title + orange `accent` word, one-sentence `body`, a `visual`), `cta` always exactly: `{"tag":"More tips?","title":"Follow for","accent":"daily IT tips","sub":"A new tip every weekday.","button":"Subscribe"}`.
   - Visual types: `button` {label}, `counter` {from,to,unit,decimals}, `phone` {side} (body text goes in `side`), `checklist` {items: max 4 short}, `bars` {before,after,labelBefore,labelAfter}, `keys` {keys: ["Ctrl","Shift","T"]} (keyboard shortcut). Use at least 2 different types per video.
   - Text length limits: hook title+accent ≤ 45 chars, point title+accent ≤ 30 chars, body ≤ 90 chars, checklist items ≤ 26 chars.
   - No invented statistics in the text. Numbers in visuals are illustrative examples only.
   - `youtube`: title ≤ 70 chars ending in `#shorts`, description = 1–2 sentences summarising the tip + "A new IT tip every weekday from RequesIT." + 5 relevant hashtags; 5 tags.
3. Preview: `python3 tools/make_short.py specs/<file>.json --preview`, then look at `/tmp/preview.jpg`. Fix overflowing or clipped text and re-preview.
4. Render: `python3 tools/make_short.py specs/<file>.json` → `videos/<name>.mp4` (with generated music).
5. Append a line to `tips-log.md`: `- <date> — <slug> — <youtube title>`.
6. Commit everything and push to `main`.
7. Schedule in Metricool (blogId `8487346`, YouTube only): media = `https://raw.githubusercontent.com/SebahattinDemirbilek/Requesit-shorts/main/videos/<name>.mp4`, date today 17:30 Europe/Amsterdam, `youtubeData`: type `short`, privacy `public`, madeForKids false, category `SCIENCE_TECHNOLOGY`, title/tags from the spec; post text = the description.
8. If Metricool refuses (e.g. free plan limit of 20 posts/month reached) do not retry: report it.

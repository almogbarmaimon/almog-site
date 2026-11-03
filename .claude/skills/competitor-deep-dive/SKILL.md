---
name: competitor-deep-dive
description: >-
  Deep analysis of one competitor (Instagram account, site, ads, reputation):
  real posts, exact hooks, comment themes, funnel, offer and price, and what
  can be learned. Works for Almog's own competitors and for a business
  client's competitors. Use when Almog sends a competitor ("תוסיפי למתחרים",
  screenshot, link) and wants more than a profile summary.
---

# competitor-deep-dive

A profile screenshot shows what a competitor *says*. This skill looks at what
they *do* and how the audience *reacts*. Every claim in the output points to a
specific post, comment, page or ad that was actually seen. Nothing is guessed.

## Where it runs

Instagram, Facebook, the Meta Ad Library and most competitor sites are blocked
from the cloud sandbox. Run this skill on Almog's computer (Remote Control session),
with a browser (Playwright, persistent profile in `~/.claude/ig-browser`).
Instagram shows more when logged in: Almog logs in once, in that browser, with
her own account. Read only: never like, follow, comment, DM or save.
No paid scrapers or APIs (no Apify, no Gemini).

If only the cloud is available: use WebSearch and Almog's screenshots, and mark
every section that could not be seen with "⚠️ חסר:".

## Steps (cap: about 40 browser actions per competitor)

1. **Profile (5 min):** bio word for word, link in bio and where every link
   goes, highlights (name + what is inside the first 2–3), pinned posts,
   followers / posts, posting frequency over the last 30 days.
2. **Content sample:** the last 12 posts + the 3 most-viewed reels (Reels tab,
   view count). For each, a row:
   date | format (talking head / text on video / carousel / recipe / before-after / collab) |
   hook: the exact on-screen text and first spoken sentence (first 2 s) |
   topic | CTA | views or likes | comments count.
3. **Comments:** on the 5 posts with the most comments, read the top ~20
   comments. Group them: questions (what people don't understand), objections
   (price, time, "doesn't work for me"), pain language in the audience's own
   words, praise, and how/whether the competitor answers (speed, DM push,
   keyword-to-DM bot). Quote short phrases only, never usernames.
4. **Funnel:** click every bio link. For each landing page: promise (headline),
   audience, what is included, price or "price on call", guarantee, social
   proof type, form fields, CTA, WhatsApp/booking path, tracking (Meta pixel,
   UTM in the link). Screenshot the page above the fold.
5. **Paid ads:** Meta Ad Library (facebook.com/ads/library, country Israel,
   search the page name): number of active ads, start dates (an ad running
   for months is a winner), format, hook, landing page. Free and public.
6. **Reputation and price:** WebSearch + browser on Google reviews, Facebook
   groups, forums (Tapuz, Reddit), news articles, Midrag/Easy. Look for price
   mentions, complaints, and what clients praise. Mark each price as
   "מאומת" (seen on the competitor's own page) or "לא מאומת" (third party).
7. **Synthesis:** fill the output template. Check every "learn" item against
   the fixed rules below before writing it.

## Output (Hebrew, RTL)

Append a section to `/mnt/project-files/research/competitors.md` (for a client: the client's Drive folder)
(same header style: `## עדכון DD.MM.YYYY: <name> (@handle, site)`), and save the full
post table to `/mnt/project-files/research/competitors/<handle>-YYYY-MM-DD.md`.

```
### תמונת מצב (3 שורות)
### 12 הפוסטים: טבלה (תאריך | פורמט | הוק מדויק | נושא | CTA | צפיות/לייקים | תגובות)
### 3 ההוקים הכי חזקים, ולמה הם עובדים
### מה הקהל שלו אומר בתגובות (שאלות / התנגדויות / שפת כאב / שבחים)
### המשפך: ביו ← דף ← הצעה ← מחיר ← הנעה לפעולה
### מודעות פעילות (Ad Library)
### מוניטין ומחיר (עם מקור לכל טענה)
### מה לומדים: עד 5, כל אחד עם "איך זה נראה אצלנו (או אצל הלקוחה)" במשפט
### מה לא לאמץ
### ⚠️ חסר:
```

Then update the row in Drive sheet "מחקר ופיתוח", tab "מתחרים" (columns: שם |
שוק | הצעה | מחיר | ערוץ מרכזי | חוזקה | פער שאפשר למלא | תאריך בדיקה),
with "למי: marketing, content" (or client-content) in the gap column.
For a client competitor: save only in the client's Drive folder, never in the repo.

## The value: hooks and objections

The most useful parts are (a) hooks that already work on this audience in Israel and (b) the audience's objections in their own words. Hand both to
`sm-hook-variations` / `ig-reel` as *patterns* (structure, angle), never as
text to copy.

## Fixed rules (from CLAUDE.md, apply to every "learn" item)

- Use competitors' ideas and structures, never their wording, images or videos.
- No promised results (followers, views, leads, sales).
- Testimonials: only the approved ones, word for word.
- Never mix clients: a competitor analysis for one client is never shown to another.
- Competitor data is public business info. Commenters are private people:
  no names, handles or photos in any output.

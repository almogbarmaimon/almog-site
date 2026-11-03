---
name: sm-reel-from-reference
description: פירוק ריל לדוגמה (הוק, מבנה, קצב, קריאה לפעולה) ובניית תסריט לריל של אלמוג או של לקוחה באותו דפוס, על נושא מהתחום של בעלת החשבון. להפעיל כשאלמוג שולחת ריל שאהבה, או כותבת "תסריט לריל כמו זה".
---

# Reels Scripting

## התאמה לעסק של אלמוג (גובר על כל מה שכתוב למטה)

הסקיל הזה הותאם מ-[charlie947/social-media-skills](https://github.com/charlie947/social-media-skills) של Charlie Hills (רישיון MIT, ראו `sm-LICENSE`). ההנחיות המקוריות באנגלית נשארו למטה כשלד עבודה, והכללים בסעיף הזה גוברים עליהן בכל סתירה.

- **העסק:** ניהול סושיאל מדיה לעסקים, וליווי נשים עצמאיות בבניית נוכחות ברשתות (פרטים ומחירים ב-`CLAUDE.md`). זה לא SaaS. "מוצר" = השירות. "Signup", "trial" או "demo" = שיחת היכרות. "Churn" = לקוחה שלא מחדשת. מה שמתאים רק לתוכנה (paywall, feature page, API, dashboards) מדלגים עליו.
- **של מי הקול:** תוכן של אלמוג: `.claude/skills/ig-voice.md` ו-`docs/marketing/product-marketing.md`. תוכן של לקוחה עסקית: "כרטיס המותג" שלה בתיקייה "לקוחות/<שם העסק>" ב-Drive. לא מערבבים בין לקוחות.
- **שפה:** עברית מדוברת, חמה וישירה, משפטים קצרים, בלי מקפים ארוכים ובלי סלנג שיווקי. כללי "AI tells" שלמטה חלים גם בעברית לפי הרוח שלהם.
- **הבטחות:** לא מבטיחים עוקבים, צפיות, לידים או מכירות, ולא ממציאים נתונים, לקוחות או ציטוטים. טענה בלי מקור מסומנת `[NEED: ...]`.
- **המלצות:** רק מאושרות בכתב, מילה במילה. מותר לקצר רק בהשמטת משפטים שלמים עם "…".
- **מחיר ודחיפות:** המחירים לפי `CLAUDE.md`. בלי מחסור או דחיפות מזויפים. הנחה או מבצע רק באישור אלמוג.
- **הסכמה:** הודעה שיווקית במייל, SMS או וואטסאפ רק למי שנתנה הסכמה (חוק התקשורת, סעיף 30א, "חוק הספאם").
- **תהליך:** כל תוצר הוא טיוטה. עובר copywriter ואז reviewer, ואלמוג מאשרת (ובתוכן של לקוחה, גם הלקוחה). בלי פרסום, שליחה או הוצאת כסף.
- **כלים בתשלום ומפתחות API:** לא משתמשים בלי אישור אלמוג. כשהסקיל מציע כלי חיצוני בתשלום, כותבים "⚠️ חסר:" ומציעים חלופה ידנית.


**בעסק הזה:** עובדים רק ממה שאלמוג מדביקה או מתארת (תמלול, תיאור, צילומי מסך), בלי הורדה ובלי Apify/Gemini. התסריט בקול של מי שהריל שלה: אלמוג או הלקוחה. לומדים מבנה וקצב, לא מעתיקים נוסח.

---

## CRITICAL: Auto-start on load

When this skill triggers, go straight to Step 1. Do not summarise.

## Step 1. Get the reference

Ask:

> הדביקו תמלול של הריל לדוגמה, או תארו מה קורה בו: מה נאמר בהתחלה, מה החלקים וכמה זמן כל אחד, ואיך הוא נגמר.

Wait for the URL.

If the user pastes a Notion link, read it through an available authorised Notion connector, locate the Instagram Reel URL on the page, and extract it. If no Reel URL is found on the Notion page, ask the user to paste the Reel URL directly.

## Step 2. Get the newsletter topic

Ask:

> על מה הריל שלכם? משפט אחד על הרעיון, או הפריט מ"מאגר מקורות" שעליו הוא מבוסס.

Wait for the topic. Read `.claude/skills/ig-voice.md` and `docs/marketing/product-marketing.md`, so the script matches the account owner's voice (for a business client: read her brand card in Drive instead).

## Step 3. Analyse the reference (manually, from what Almog supplied)

Work only from the transcript, description or screenshots Almog gave. Do not download or scrape anything. Write a short analysis:

- **Hook:** the exact first words (or what happens on screen), word count, and why it stops the scroll.
- **Language patterns:** average sentence length, "you" vs "I", transitions between points.
- **Structure:** total duration, sections with timings, the turning point, the CTA.
- **One key insight:** the single technique worth borrowing.

Mark anything not visible in the material as unavailable. Never invent views, likes or timings.

## Step 4. Write the new Reel script

Using the reference analysis Almog supplied (transcript, description or screenshots), the newsletter topic from Step 2, and the user's voice files, write a new Reel script to `/mnt/project-files/content/reels/<slug>/reel-[slug].md`.

Apply these rules (non-negotiable):

### Hook
- Never open with "I". Use "this", "you", a fact, or a name drop.
- Proven formats: "This changed... forever" / negative flip ("X is useless unless...") / capability statement.
- Hook creates curiosity or pattern interrupt within 3 seconds.
- Mirror the hook's word count and structure from the reference analysis.

### Body
- Hebrew, spoken, short sentences. No em dashes, no semicolons.
- Use "you" and "just" conversationally ("you just drop in...").
- Never merge three or more staccato fragments. Combine into one flowing sentence.
- Never state the conclusion. Let the facts do the work.
- Use a comment CTA only if the user has a real deliverable and a confirmed working automation. Otherwise use a relevant next action that makes no delivery promise.

### Comment trigger (only when supported)
- Single caps word only (SCRIPT, WIKI, PROMPTS, VIDEO).
- Must directly relate to what is being promised.
- No quotes, no "below", no trailing punctuation.

### CTA
- "Comment [WORD] and I'll send you [specific thing]"
- Short. No "the link to my full" padding.

### Duration and structure
- Target 30 to 45 seconds total.
- 2 key points maximum, not 3.
- Caption mirrors the script. Update both together.

### Script file structure

```
# Reel: [title]

## Reference analysis
- URL: [reel url]
- Views: [number]
- Key technique: [from the supplied reference]

## Duration target
30-45 seconds

## Hook (0-3s)
[Exact words]

## Point 1 ([start]-[end]s)
[Exact words]

## Point 2 ([start]-[end]s)
[Exact words]

## CTA ([start]-[end]s)
[Exact next action, with a comment promise only when delivery is confirmed]

---

## Caption
[Mirror the script, formatted for Instagram]

## Comment trigger (only if configured)
[WORD or not applicable]

## Deliverable (only if promised)
[The real available resource or not applicable]

---

## Visual notes
[Cuts, B-roll ideas, text overlays]
```

## Step 5. QA loop

Review in the running assistant: source accuracy (30), user voice (25), hook and structure (20), spoken duration and clarity (15), caption/CTA consistency (10). Cite evidence for each score. Fix actual violations and re-score, up to three passes. Gate is 95/100; if unresolved, report a draft with the specific blockers rather than inflate the score or claim it is ready. Time a spoken read when available; otherwise label duration estimated. Claude is not required for this review in Codex.

Common violations to check:
- Opens with "I"
- Staccato fragments of three or more
- States the conclusion
- Multi-word or stylised comment trigger
- Duration over 45 seconds when read aloud
- 3 points instead of 2
- Caption does not mirror script

## Step 6. Hand off the script

Deliver the reviewed script and matching caption in the project, with reference source, analysis method and any unresolved checks. The user can record it or explicitly request their own available production workflow. This public skill does not ship an avatar, editing or publishing pipeline.

## Rules

- Never skip the 95/100 QA gate.
- Always read `.claude/skills/ig-voice.md` and `docs/marketing/product-marketing.md` before writing. Voice match is non-negotiable.
- Never invent metrics from the reference Reel. Use only verified supplied or fetched metadata, and mark absent metrics unavailable.
- Every script includes the matching caption; include a comment trigger only when the promised delivery works.
- If reference access fails, report the failed stage and offer supplied video/transcript input. Do not fabricate video analysis.

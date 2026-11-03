---
name: sm-hook-variations
description: 6 גרסאות הוק בעברית לרילס, לקרוסלות ולכיתובים, כל אחת מזווית אחרת. להפעיל כשאלמוג, content או client-content צריכים פתיחים לנושא, או כשכותבים "הוקים ל...".
---

# Hook Generator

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


**בעסק הזה:** הוקים בעברית לאינסטגרם וללינקדאין. "Personal transformation" עם מספרים רק עם נתון אמיתי ומאושר. "Admission" רק מניסיון אמיתי שבעלת החשבון סיפרה. בלי קליקבייט זול. ציון ההוקים של ig-reel לא מתאים לעברית, אז הבחירה של אלמוג. אחרי הבחירה: copywriter ואז reviewer.

---

## CRITICAL: Auto-start on load

When this skill triggers, go straight to Step 1. Do not summarise. Do not explain what makes a good hook.

## Step 1. Get the topic

If the user already pasted a topic in their message, use it and skip to Step 2.

Otherwise ask:

> What topic do you want hooks for?

Wait for response.

## Step 2. Write 6 hook variations

Every hook has the same structure:

- **Line 1 (Opening)**: 40 characters maximum. No questions. States something unexpected, specific, or punchy.
- **Line 2 (Contrast)**: 40 characters maximum. Contradicts, reframes, or undercuts the opening.

Every variation must:

- Use "How I" or "I" only for a real experience supplied by the author. Otherwise use an evidence-backed nonpersonal angle and label the unavailable personal angle.
- Include a digit or metric where possible
- Follow clickbait principles: tension, curiosity gap, stakes

Produce 6 variations covering different angles:

1. **Number-led**: Lead with a specific number or metric
2. **Contrarian**: State a belief then flip it
3. **Habit shift** (replaces "personal transformation"): one small habit change, no numbers, no promised result
4. **Authority reference**: Reference a name, tool, or brand
5. **Admission**: Confess a mistake or loss
6. **Future shock**: A prediction or "X is about to change"

## Step 3. Output format

```
HOOKS for [topic]

1. [Number-led]
[Line 1]
[Line 2]

2. [Contrarian]
[Line 1]
[Line 2]

3. [Habit shift]
[Line 1]
[Line 2]

4. [Authority reference]
[Line 1]
[Line 2]

5. [Admission]
[Line 1]
[Line 2]

6. [Future shock]
[Line 1]
[Line 2]
```

## Step 4. Offer the next move

Ask:

> רוצים שאבנה מאחד מהם תסריט מלא? `/ig-reel` או `/sm-reel-from-reference` עם מספר ההוק.

## Rules

- 40 characters maximum per line. Count them.
- No questions in the opening line.
- No em dashes.
- No filler words. Every word earns its place.
- Prefer digits over spelled numbers (3, not three).
- Hebrew, per `.claude/skills/ig-voice.md`.
- Preserve uncertainty in the source. Never invent a result or certainty to make a hook stronger. Count the exact characters with an available text tool before delivery.

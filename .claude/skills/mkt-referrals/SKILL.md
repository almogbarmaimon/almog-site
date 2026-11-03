---
name: mkt-referrals
description: תכנון תוכנית המלצות והפניות מלקוחות: רגעי טריגר, איך משתפים, תמריץ ומדידה. להפעיל כשלקוח מסיים חבילה, כשבונים תוכנית "חבר מביא חבר", או כשרוצים יותר המלצות מפה לאוזן.
---

# Referral & Affiliate Programs

## התאמה לעסק של אלמוג (גובר על כל מה שכתוב למטה)

הסקיל הזה הותאם מ-[coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) של Corey Haines (רישיון MIT, ראו `mkt-LICENSE`). ההנחיות המקוריות באנגלית נשארו למטה כשלד עבודה, והכללים בסעיף הזה גוברים עליהן בכל סתירה.

- **העסק:** ניהול סושיאל מדיה לעסקים, וליווי נשים עצמאיות בבניית נוכחות ברשתות (פרטים ומחירים ב-`CLAUDE.md`). זה לא SaaS. "מוצר" = השירות. "Signup", "trial" או "demo" = שיחת היכרות. "Churn" = לקוחה שלא מחדשת. מה שמתאים רק לתוכנה (paywall, feature page, API, dashboards) מדלגים עליו.
- **של מי הקול:** תוכן של אלמוג: `.claude/skills/ig-voice.md` ו-`docs/marketing/product-marketing.md`. תוכן של לקוחה עסקית: "כרטיס המותג" שלה בתיקייה "לקוחות/<שם העסק>" ב-Drive. לא מערבבים בין לקוחות.
- **שפה:** עברית מדוברת, חמה וישירה, משפטים קצרים, בלי מקפים ארוכים ובלי סלנג שיווקי. כללי "AI tells" שלמטה חלים גם בעברית לפי הרוח שלהם.
- **הבטחות:** לא מבטיחים עוקבים, צפיות, לידים או מכירות, ולא ממציאים נתונים, לקוחות או ציטוטים. טענה בלי מקור מסומנת `[NEED: ...]`.
- **המלצות:** רק מאושרות בכתב, מילה במילה. מותר לקצר רק בהשמטת משפטים שלמים עם "…".
- **מחיר ודחיפות:** המחירים לפי `CLAUDE.md`. בלי מחסור או דחיפות מזויפים. הנחה או מבצע רק באישור אלמוג.
- **הסכמה:** הודעה שיווקית במייל, SMS או וואטסאפ רק למי שנתנה הסכמה (חוק התקשורת, סעיף 30א, "חוק הספאם").
- **תהליך:** כל תוצר הוא טיוטה. עובר copywriter ואז reviewer, ואלמוג מאשרת (ובתוכן של לקוחה, גם הלקוחה). בלי פרסום, שליחה או הוצאת כסף.
- **כלים בתשלום ומפתחות API:** לא משתמשים בלי אישור אלמוג. כשהסקיל מציע כלי חיצוני בתשלום, כותבים "⚠️ חסר:" ומציעים חלופה ידנית.


**בעסק הזה:** רגעי טריגר: אחרי דוח חודשי טוב, אחרי חודש 3, בסוף תהליך ליווי. תמריץ למפנה = שינוי מחיר, רק באישור אלמוג.

---

## Before Starting

**Check for product marketing context first:**
If `docs/marketing/product-marketing.md` exists (or `.claude/product-marketing.md`, or the legacy `product-marketing-context.md` filename, in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Gather this context (ask if not provided):

### 1. Program Type
- Customer referral program, affiliate program, or both?
- B2B or B2C?
- What's the average customer LTV?
- What's your current CAC from other channels?

### 2. Current State
- Existing referral/affiliate program?
- Current referral rate (% who refer)?
- What incentives have you tried?

### 3. Product Fit
- Is your product shareable?
- Does it have network effects?
- Do customers naturally talk about it?

### 4. Resources
- Tools/platforms you use or consider?
- Budget for referral incentives?

---

## Should You Engineer Virality First?

Before building a reward-driven program, check whether virality can be **built into the product** — often cheaper and more durable than paid referrals. But **don't force virality where it doesn't naturally fit.**

Place the product on the **Viral Potential Spectrum**:
- **Natural** (build for it): collaboration tools, communication tools, user-facing outputs — every use exposes the product to non-users.
- **Limited** (don't force it): backend, competitive-advantage, internal-only, and infrastructure products. Invest in referral programs, content, and partnerships instead.

If the product is on the natural end, consider **product-embedded viral mechanisms** (Powered By badges, exposure loops, social sharing, embeds, watermarks) before or alongside a reward program.

**For the spectrum diagnostic, the 7 viral mechanisms, value-presentation and timing best practices, and affiliate power-law mechanics**: See [references/viral-mechanisms.md](references/viral-mechanisms.md)

---

## Referral vs. Affiliate

### Customer Referral Programs

**Best for:**
- Existing customers recommending to their network
- Products with natural word-of-mouth
- Lower-ticket or self-serve products

**Characteristics:**
- Referrer is an existing customer
- One-time or limited rewards
- Higher trust, lower volume

### Affiliate Programs


**Best for:**
- Reaching audiences you don't have access to
- Content creators, influencers, bloggers
- Higher-ticket products that justify commissions

**Characteristics:**
- Affiliates may not be customers
- Ongoing commission relationship
- Higher volume, variable trust

---

## Referral Program Design

### The Referral Loop

```
Trigger Moment → Share Action → Convert Referred → Reward → (Loop)
```

### Step 1: Identify Trigger Moments

**High-intent moments:**
- Right after first "aha" moment
- After achieving a milestone
- After exceptional support
- After renewing or upgrading

### Step 2: Design Share Mechanism

**Ranked by effectiveness:**
1. In-product sharing (highest conversion)
2. Personalized link
3. Email invitation
4. Social sharing
5. Referral code (works offline)

### Step 3: Choose Incentive Structure

**Single-sided rewards** (referrer only): Simpler, works for high-value products

**Double-sided rewards** (both parties): Higher conversion, win-win framing

**Tiered rewards**: Gamifies referral process, increases engagement

**Present the reward with the bigger-*feeling* number** — "lead with the larger number" (say "$10 off," not "40% off," on a low-priced product). Reward at the **aha moment or milestone**, not signup. Reduce friction: one-click share, pre-written messages.

**For examples and incentive sizing**: See [references/program-examples.md](references/program-examples.md)

**For product-embedded virality, value-presentation rules, and affiliate power-law mechanics**: See [references/viral-mechanisms.md](references/viral-mechanisms.md)

---

## Program Optimization

### Improving Referral Rate

**If few customers are referring:**
- Ask at better moments
- Simplify sharing process
- Test different incentive types
- Make referral prominent in product

**If referrals aren't converting:**
- Improve landing experience for referred users
- Strengthen incentive for new users
- Ensure referrer's endorsement is visible

### A/B Tests to Run

**Incentive tests:** Amount, type, single vs. double-sided, timing

**Messaging tests:** Program description, CTA copy, landing page copy

**Placement tests:** Where and when the referral prompt appears

### Common Problems & Fixes

| Problem | Fix |
|---------|-----|
| Low awareness | Add prominent in-app prompts |
| Low share rate | Simplify to one click |
| Low conversion | Optimize referred user experience |
| Fraud/abuse | Add verification, limits |
| One-time referrers | Add tiered/gamified rewards |

---

## Measuring Success

### Key Metrics

**Program health:**
- Active referrers (referred someone in last 30 days)
- Referral conversion rate
- Rewards earned/paid

**Business impact:**
- % of new customers from referrals
- CAC via referral vs. other channels
- LTV of referred customers
- Referral program ROI

### Typical Findings

- Referred customers have 16-25% higher LTV
- Referred customers have 18-37% lower churn
- Referred customers refer others at 2-3x rate

---

## Launch Checklist

### Before Launch
- [ ] Define program goals and success metrics
- [ ] Design incentive structure
- [ ] Build or configure referral tool
- [ ] Create referral landing page
- [ ] Set up tracking and attribution
- [ ] Define fraud prevention rules
- [ ] Create terms and conditions
- [ ] Test complete referral flow

### Launch
- [ ] Announce to existing customers
- [ ] Add in-app referral prompts
- [ ] Update website with program details
- [ ] Brief support team

### Post-Launch (First 30 Days)
- [ ] Review conversion funnel
- [ ] Identify top referrers
- [ ] Gather feedback
- [ ] Fix friction points
- [ ] Send reminder emails to non-referrers

---

## Email Sequences

### Referral Program Launch

```
Subject: You can now earn [reward] for sharing [Product]

We just launched our referral program!

Share [Product] with friends and earn [reward] for each signup.
They get [their reward] too.

[Unique referral link]

1. Share your link
2. Friend signs up
3. You both get [reward]
```

### Referral Nurture Sequence

- Day 7: Remind about referral program
- Day 30: "Know anyone who'd benefit?"
- Day 60: Success story + referral prompt
- After milestone: "You achieved [X]—know others who'd want this?"

---

## Review Programs

Reviews are the other half of customer advocacy. For review-request programs, responding to reviews, reputation triage, and reusing testimonials with permission (G2, Capterra, Trustpilot, Google, app stores), see [references/review-programs.md](references/review-programs.md). Platform rules differ, so check [references/review-platform-rules.md](references/review-platform-rules.md) before proposing incentives or automation.

## Task-Specific Questions

1. What type of program (referral, affiliate, or both)?
2. What's your customer LTV and current CAC?
3. Existing program or starting from scratch?
4. What tools/platforms are you considering?
5. What's your budget for rewards/commissions?
6. Is your product naturally shareable?

---

## Related Skills

- **launch**: For launching referral program effectively
- **emails**: For referral nurture campaigns
- **marketing-psychology**: For understanding referral motivation
- **analytics**: For tracking referral attribution

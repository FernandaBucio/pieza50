# 04 · MVP Blueprint
### What we build, what we exclude, how we test it — plus data, privacy and safety

---

## 1. The MVP in one paragraph

A mobile web app (installable PWA) for **CFA Level I candidates sitting in a given window**. She enters one dated goal, confirms the capabilities it requires, and states her weekly capacity. Each day she rates energy, focus and stress in three taps and receives **one matched method with a one-sentence reason**. She runs the session in-app, rates the result, and the rating changes what gets matched next. Weekly, she sees her pace and three honest re-plan options. Every ~28 days, once thresholds are met, she gets a tiered insight about her own patterns. At the end she gets an operating manual of what held true for her.

---

## 2. Scope

### 2.1 In

| # | Feature | Why it is in |
|---|---|---|
| 1 | Onboarding: goal, date, verifier, volume, capacity | Without a dated goal there is no allocation problem to solve |
| 2 | Capability derivation, user-adjustable | The trust moment; also the differentiator made visible |
| 3 | Daily check-in — energy, focus, stress (3 taps) | The entire data substrate. Must be ≤10 seconds. |
| 4 | Optional biology: cycle day, sleep hours, symptoms | Differentiator. Fully skippable. |
| 5 | Rules-based matcher + reason string | The core intelligence |
| 6 | Hard gates (stress, sleep, missed-days, crisis) | Safety and credibility |
| 7 | 12-tool library with 4-part descriptions and tiers | The methods |
| 8 | In-app session runner + 1–5 outcome rating | Mastery experience; closes the measurement loop |
| 9 | Weekly plan with pace, and re-plan with 3 options | Solves P2 (plan brittleness) |
| 10 | Pattern engine + 3-tier insight cards + responses | The payoff; the retention driver |
| 11 | The creature (parametric, one identity) | Warmth, shareability, the mirror |
| 12 | Data controls: view, export, granular delete | Non-negotiable; also a marketing asset |
| 13 | Crisis routing | Non-negotiable |
| 14 | End-of-window operating manual + share artifact | Retention + the growth loop |

### 2.2 Out — and why

| Cut | Reason |
|---|---|
| **"Girl Talk" / community** | A separate product with moderation, safety and liability burden. Will consume the team. |
| **AI chat interface** | Positioning (doc 01 §3.4) and safety. Narration only, never conversation. |
| **Native iOS/Android** | PWA ships 6–8 weeks sooner. Go native when retention is proven and you need HealthKit depth. |
| **Wearable integration (Oura/Whoop/Apple Health)** | Highest-value *post-MVP* item. Manual sleep entry is enough to test the hypothesis. |
| **Multiple life stages** | Menstrual only; perimenopause second (doc 03 §4.10) |
| **More than 2 goals** | Breaks allocation (doc 02 §2.2) |
| **Streaks, badges, levels, XP** | Contradicts principle 4. Never build these. |
| **Social feed, friends, leaderboards** | Wrong product |
| **Adolescent users** | Consent and safety burden (doc 01 §1.3) |
| **Library beyond 12 tools** | Quality over catalogue |
| **ML recommender** | No data yet; rules are more honest and currently better (doc 02 §5.1) |

### 2.3 The ruthless version

If you need to ship in six weeks instead of twelve, cut to: **check-in → matched tool + reason → session → rating → weekly pace**. Features 1, 3, 5, 7, 8, 9, 12, 13. No creature, no patterns, no biology. That still tests the central hypothesis (*will she log daily and does matching feel right?*) and it is the hypothesis everything else depends on.

---

## 3. Build plan

| Phase | Weeks | Output | Gate to proceed |
|---|---|---|---|
| **0 · Concierge** | 1–2 | No code. 10 CFA candidates, a spreadsheet, you matching tools manually by WhatsApp each morning. | ≥6 of 10 log for 10 consecutive days |
| **1 · Core loop** | 3–6 | Check-in, matcher, 12 tools, session runner, rating | ≥50% D7 retention in a 25-user cohort |
| **2 · Plan + patterns** | 7–10 | Goals, weekly plan, re-plan, pattern engine, insights | ≥40% D30; ≥1 insight per user accepted |
| **3 · Biology + creature** | 11–14 | Optional cycle layer, parametric creature, operating manual | Cycle-sharing opt-in ≥50%; no increase in deletion |
| **4 · Paid pilot** | 15–18 | Stripe, pricing test, 100 paying users | ≥25% trial→paid |

**Phase 0 is not optional and is the highest-ROI two weeks available to you.** It costs nothing, it answers the make-or-break question (will she log?), and it will teach you more about the matching rules than any amount of design work.

---

## 4. Technical MVP

Deliberately boring. Nothing here is a differentiator; all of it is replaceable.

```
Client      PWA · React + Vite · installable · offline-capable check-in
Styling     CSS custom properties, single design-token file
State       Local-first; IndexedDB; sync on connect
Backend     Postgres + a thin API (Supabase or similar is fine at this scale)
Rules       Tool library and goal maps as versioned YAML in the repo,
            compiled to JSON at build. Content is code-reviewed.
Matcher     Pure function, runs client-side. Deterministic. Unit-tested
            against a fixture suite of check-in states.
Patterns    Scheduled job; simple statistics; threshold gates from doc 02 §6.3
Narration   LLM, server-side, bounded payload + output validator + template
            fallback. Off by default behind a flag until the validator is tested.
Analytics   Self-hosted or EU-hosted. NO third-party SDK may see biology fields.
```

**Two non-negotiables:**
1. **The matcher runs client-side and deterministically.** Her check-in can produce a recommendation without a network round trip, and the same inputs always produce the same output. This is testable, debuggable and privacy-preserving.
2. **Biology fields never enter the analytics pipeline.** Not hashed, not aggregated, not "anonymised." Enforce with a field-level allowlist in the event schema, tested in CI.

---

## 5. Data map

| Field | Necessity | Storage | Retention | Third parties |
|---|---|---|---|---|
| Email | Required (auth) | Server | Until deletion | Auth + email provider |
| Goal, date, verifier, volume | Required | Server | Until deletion | None |
| Capacity, schedule | Required | Server | Until deletion | None |
| Energy / focus / stress | Core | Local + server | Until deletion | None |
| Session records, ratings | Core | Local + server | Until deletion | None |
| **Sleep hours** | Optional | Local + server | User-set: 90d / 1y / forever | **None** |
| **Cycle day / period dates** | Optional | Local + server, **encrypted at rest with a per-user key** | User-set: 90d / 1y / forever | **None, ever** |
| **Symptoms** | Optional | Same as cycle | Same | **None, ever** |
| Insight responses | Core | Server | Until deletion | None |
| Product analytics events | Required | EU-hosted | 13 months | Analytics processor, **allowlisted fields only** |

---

## 6. Privacy principles — and they are product features

1. **Optional means optional.** The product is fully functional with zero biology data. Enforced by nullable schema (doc 02 §8), and tested — there is a QA path that runs the whole product with biology off.
2. **Granular consent.** Cycle, symptoms and sleep are three separate switches, each revocable, each with its own retention setting.
3. **Local-first for sensitive fields.** Check-ins and cycle data are written locally first and are usable offline.
4. **Hard delete means hard delete.** Deleting cycle data removes it from primary, replicas and backups within 30 days, and **regenerates affected insights** rather than leaving orphaned conclusions on screen. Confirm in writing.
5. **No sale, no ad targeting, no data-sharing partnerships. Ever.** Put it in the founding documents, not just the privacy policy.
6. **Export on demand**, machine-readable, one tap.
7. **Plain-language policy**, at most one page, written before the legal version.

### 6.1 Regulatory assessment **[Needs counsel]**

| Regime | Applies? | Implication |
|---|---|---|
| **GDPR (EU/UK)** | Yes if any EU/UK user | Cycle and symptom data are **special category** (Art. 9 health data). Requires explicit consent, DPIA, lawful basis, DSR process, likely an EU representative. |
| **US state privacy laws** | Yes — several states now treat reproductive-health data as sensitive requiring opt-in consent | Opt-in, not opt-out. Several states also restrict geolocation near health facilities (we collect none — keep it that way). |
| **Post-*Dobbs* exposure** | **Material US risk** | Cycle data has been subject to legal-process requests. Mitigations: minimise, encrypt per-user, retain briefly by default, publish a transparency and law-enforcement-request policy, consider EU-only storage. **Get counsel before storing US cycle data at scale.** |
| **HIPAA** | Probably not | We are not a covered entity and not billing insurance. Changes immediately if you pursue employer or health-plan distribution — which is a real reason to be cautious about the B2B2C path. |
| **FDA / MHRA medical device** | Not if we stay in wellness | Triggered by diagnostic or treatment claims. **This is a marketing constraint as much as a product one** — doc 03 §7 is the control. |
| **Apple App Store** | On native | Health data rules; no sharing with third parties for advertising |

**Recommendation:** EU-hosted storage from day one even for US users. It costs nothing at this scale, it is the stricter standard, and "your cycle data is stored in the EU and never leaves" is a line that will genuinely win you users in this category.

---

## 7. Safety boundaries

### 7.1 The line

> Cadence supports **goal pursuit and performance** for people who are functioning. It does not assess, treat or manage mental or physical illness.

### 7.2 Crisis routing

Triggered by: self-harm or suicidality language in any free-text field; sustained stress = 5 with energy = 1 for ≥7 days; explicit user request for help.

**Response:** exit the recommender entirely. No tool is offered. A single plain screen with region-appropriate crisis resources, a clear statement that the app is not a crisis service, and one action: *"Show me resources."* No creature, no data, no cheerfulness. **Do not attempt to help.** Route.

### 7.3 Referral prompts (non-crisis)

| Signal | Response |
|---|---|
| Stress 5 for 10+ days | *"This has been high for a while. That is more than a focus tool can help with — it may be worth talking to someone."* + resources |
| Severe cycle symptoms reported repeatedly | *"These are worth raising with a clinician — symptoms this consistent can be treatable."* Never diagnose. Never name a condition. |
| Sleep <5h for 7+ days | *"Sleep this short is the strongest predictor of the drops you're seeing. Worth a clinician."* |
| Disordered-eating or over-exercise indicators | Suppress all performance recommendations. Route. |

### 7.4 Anti-harm design rules

- **No streaks.** They punish exactly the weeks she most needs flexibility.
- **No negative framing of missed days.** "Behind" is replaced by "recoverable in week 5."
- **No comparison to other users.** Ever.
- **No push notification may contain a guilt frame.** Review every notification string against this.
- **The product must be pleasant to abandon.** If she stops, it stops. One re-entry message, then silence.

---

## 8. How we test it

### 8.1 Pre-build (phase 0)

| Question | Method | Pass bar |
|---|---|---|
| Will she log 3 numbers daily? | Concierge, 10 users, 14 days | ≥60% of days logged by ≥6 users |
| Does the reason string land? | Show 5 matches, ask "does this make sense for you?" | ≥80% yes |
| Honest vs. confident framing | A/B two copy blocks about cycle evidence | Honest version rated more trustworthy and more likely to pay |
| Does the creature help? | Today screen, with and without | No negative effect on perceived credibility |

### 8.2 Post-launch metrics

| Metric | Why | Target |
|---|---|---|
| **Activation**: first session <24h | The only onboarding metric that matters | 55% |
| **Check-in rate**: days logged / days enrolled | The substrate for everything | 60% at week 4 |
| **D30 retention** | The real signal in this category | 40% |
| **Window completion**: still active at goal date | The product's actual promise | 45% |
| **Insight acceptance**: "feels like me" rate | Is the pattern engine right? | 60% |
| **Match quality**: mean post-session rating vs. random holdout | Is the matcher better than nothing? | +0.5 points |
| **Biology opt-in** | Is the trust framing working? | 50% |
| **Second goal within 60d** | Does it survive the window? | 35% |
| **Trial → paid** | Business viability | 25% |

**The one to watch:** D30. In a category where D1 is easy and D30 is brutal, D30 is the only number that distinguishes a product from a download.

### 8.3 What would falsify the thesis

Write these down now, before you are emotionally invested:

- Check-in rate below 35% at week 4 → the daily data substrate does not exist → **the whole architecture fails.** Pivot to a weekly-planning product.
- Insight acceptance below 40% → the pattern engine is producing noise → raise thresholds or cut the feature.
- Cycle patterns fail to replicate across cycles for >70% of users → the biology differentiator is weaker than hoped → **the honest response is to say so in-product and lean on sleep and behaviour.** The product survives this; the marketing has to change.
- Matcher no better than random → the intelligence is theatre → fix the rules or ship a simpler product honestly.

---

## 9. First 90 days

```
Wk 1-2    Concierge study. 10 CFA candidates. Spreadsheet + WhatsApp.
          Hire science reviewer (fractional). Trademark search on the name.
Wk 3-6    Core loop PWA. 12 tools authored and reviewed. Matcher + fixtures.
          Closed cohort of 25.
Wk 7-10   Goals, plan, re-plan, pattern engine. Cohort to 100.
          Clinical advisor review of CBT tools + crisis routing.
Wk 11-14  Biology layer, creature, operating manual. Privacy counsel review.
          Public waitlist opens.
Wk 15-18  Pricing test, Stripe, paid pilot of 100. Publish the first
          outcome data from the December sitting.
```

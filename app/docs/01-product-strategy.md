# 01 · Product Strategy
### Who we serve, the problem, positioning, differentiation

> **Status:** Decisions made, not options listed. Where I made a call you may disagree with, it is marked **[Decision]** with the reasoning and the alternative I rejected. Open items are marked **[Needs you]**.

---

## 0. The five decisions this document makes

| # | Decision | Rejected alternative |
|---|---|---|
| 1 | Narrow from "ambitious women" to **women inside a dated, externally-verified preparation window** | "Ambitious professionals" broadly — too diffuse to acquire or measure |
| 2 | The product is a **capacity allocation system**, not a productivity app with a cycle layer | Habit tracker, cycle tracker, AI companion, mental-health app |
| 3 | **One creature with continuous identity**, whose expression shifts — not a cast of phase creatures | Ember / Sprout / Mallow as separate per-phase characters |
| 4 | Biology enters as **one input among four**, never as a verdict | Cycle-phase-driven recommendations |
| 5 | The evidence tier is a **visible UI primitive**, not a disclaimer in settings | Footnotes, a "science" page, trust-us tone |

---

## 1. Target user

### 1.1 The primary segment

**Women aged roughly 26–38 who are inside a dated, externally-verified preparation window of 8–20 weeks.**

The defining attribute is not demographics or ambition. It is **structural**: she has committed to an outcome that has a *date*, a *judge other than herself*, and a *finite preparation runway*.

Concretely:

| Window | Example | Runway |
|---|---|---|
| Professional certification | CFA L1/L2, CPA, bar, USMLE, PMP, actuarial | 10–20 weeks |
| Academic milestone | Thesis defense, comprehensive exams, grant submission | 8–16 weeks |
| Athletic goal | First half marathon, marathon, triathlon | 12–20 weeks |
| Career event | Promotion cycle, interview loop at a target company, internal partner review | 6–12 weeks |
| Venture milestone | Fundraise, launch date, accelerator demo day | 8–14 weeks |

### 1.2 Why this framing, and not "ambitious women"

"Ambitious women" is a market, not a user. It cannot be acquired, segmented, or measured. The preparation window gives us five things that a broad framing does not:

1. **Frequency and importance are already established.** She is going to think about this goal daily whether or not we exist. We do not have to manufacture a reason to return — your own criterion in brief §1.
2. **A natural retention arc.** 8–20 weeks is long enough to prove retention and show a pattern across 2–4 menstrual cycles, which is the minimum for any individual-level biology insight to mean anything.
3. **Concentrated, reachable channels.** CFA study Discords, r/CFA, 300 Hours, Hal Higdon training plans, PhD Twitter, promotion-cycle communities. These are findable and dense with the exact person. "Ambitious women" is addressable only through paid social.
4. **A verifiable outcome.** She passes or she does not. She runs it or she does not. That gives us the only marketing asset that compounds in this category: *outcomes*, not testimonials about feelings.
5. **The biology layer is maximally useful here, and only here.** Cycle information is close to useless for "be a better person." It is genuinely useful for *"I have 11 weeks, 140 study hours left, and uneven capacity — where do I put the hard work?"* Allocation under a deadline is the only context where phase information has real decision value.

### 1.3 Secondary and excluded

**Expand to later (not now):** women returning from parental leave, women in career transition, graduate-school applicants, early-stage founders without a dated milestone.

**Explicitly not building for now:**
- Teenagers. The one-pager contemplates adolescents eventually. That adds COPPA/parental consent, age-appropriate design codes, and a crisis-protocol burden that will slow the core product by months. **[Decision]** Adults only at launch; revisit at Series A scale with dedicated counsel.
- Women seeking treatment for a diagnosed condition. We route, we do not treat (see §6 of doc 02).
- Anyone whose primary need is cycle tracking or conception. Flo, Clue, and Natural Cycles own that and we will lose.

### 1.4 What she is actually struggling with

From the structure of the window, four problems — in priority order:

**P1 · Allocation under uneven capacity.**
She has a fixed quantity of hard cognitive work to do and a variable-capacity body and life. Every generic plan assumes she is the same person on day 3 as on day 19. She is not — but not in the way the internet tells her either. She has no instrument for deciding *which week gets the heavy material*.

**P2 · Plans that break on first contact, then are abandoned entirely.**
A 16-week study plan is a brittle artifact. She misses four days in week 5 and the plan becomes a monument to her failure rather than a tool. There is no mechanism for *legitimate*, non-shameful re-planning that preserves the deadline.

**P3 · Method poverty.**
She knows she should study, focus, manage stress. She does not have vetted *methods*. She re-reads notes (one of the least effective study techniques in the literature) because nobody handed her retrieval practice. The gap is not motivation; it is technique.

**P4 · The attribution problem.**
When a bad week happens she cannot tell whether it was sleep, workload, stress, her cycle, or nothing at all. In the absence of data she reaches for the most available narrative — usually a self-blaming one, or a biologically deterministic one. Both are wrong and both are costly.

### 1.5 What she does instead today

| Need | Current tool | Why it fails her |
|---|---|---|
| Plan | Notion template, Google Sheet, PDF study plan | Static. Assumes constant capacity. No re-plan mechanism. |
| Execute | Forest, Flora, a kitchen timer, Pomodoro apps | Times the block; indifferent to whether the block was the right thing to do |
| Track body | Flo, Clue, Oura, Whoop | Describes the body. Never connects to the work. Oura tells her "readiness 61" and stops. |
| Learn method | YouTube, Ali Abdaal, r/getdisciplined | Unvetted, one-size, personality-driven, frequently wrong |
| Manage stress | Headspace, Calm | Separate app, separate moment, disconnected from the work that caused the stress |
| Reflect | Journal, Notes app, nothing | No structure, no pattern detection, no memory |

**The gap is the connective tissue.** Six tools, none of which talk to each other, none of which turns an observation into a decision. She is the integration layer, and she is the scarcest resource.

---

## 2. Where existing categories fail

| Category | Example | What it gets right | Structural failure |
|---|---|---|---|
| Productivity | Todoist, Motion, Sunsama | Scheduling, capture | Treats capacity as constant. The calendar does not know she slept 5 hours. |
| Cycle tracking | Flo, Clue | Normalizes the body, good data capture | Terminal insight. Tells her the phase, never what to *do* with it. Monetizes fertility, not performance. |
| Recovery wearables | Oura, Whoop | Real physiological signal, strong daily habit | Gives a score, not an action. "Readiness 61" has no verb attached. |
| Meditation / wellness | Headspace, Calm | Quality content, calm brand | Content library, not a system. No goal, no plan, no outcome. |
| Habit trackers | Streaks, Habitica | Simple loop | Streaks punish the exact weeks she most needs flexibility. Gamification reads as juvenile to this user. |
| AI companions | Replika, Pi, Rosebud | Warmth, low friction to open | No methodology. Generates plausible advice with no evidence floor. High churn once novelty fades. |
| Female-coded productivity | 28 (Wellbeen), various "cycle syncing" apps | Correctly identifies the gap | **Biologically deterministic.** Prescribes behavior by phase from weak evidence. This is the trap we must not fall into. |

### 2.1 The most important competitive point

The "cycle syncing" category — apps that tell you to do creative work in your follicular phase and rest in your luteal — is built on evidence that does not support it. Meta-analytic and review work on menstrual cycle effects on cognition consistently finds effects that are **small, inconsistent across studies, and dwarfed by between-individual variation**. Some women show strong, real, reproducible patterns. Many show none. The population-level claim is not reliable; the individual-level claim sometimes is.

**This is our opening.** Every competitor in this space either ignores biology entirely or over-claims it. The defensible position is the narrow one between them:

> We do not tell you what your cycle means. We help you find out whether it means anything for *you*, and we are honest when it does not.

That position is simultaneously the most scientifically correct, the most respectful of the user, and the hardest for a competitor to copy — because copying it requires giving up the marketing claims that drive their installs.

---

## 3. Product thesis

### 3.1 Value proposition — one sentence

> **A development system for women with a deadline: it turns one ambitious goal into the capabilities it requires, matches each to a vetted method, and learns from her own data — including her biology, when she offers it — which conditions actually produce her best work.**

**Shorter, for the app store and the landing page:**

> **Your goal, your biology, your data — turned into this week's plan.**

**The line the product repeats, from your own V3 prototype — keep it verbatim, it is the best line in all three decks:**

> **Your biology is information. Not a limitation.**

### 3.2 The transformation

She arrives managing herself by willpower, generic plans, and self-blame.
She leaves with an **operating manual for her own performance** — a small set of true, personally verified statements about the conditions under which she does her best work, and the methods that reliably move her.

That manual outlasts the goal. It is also the retention answer for "what happens after she passes the exam" (§5.3).

### 3.3 Product principles

1. **Allocation over exhortation.** We never tell her to try harder. We help her put finite capacity where it pays.
2. **Her data outranks the literature.** General findings are the prior. Her observations are the evidence. When they disagree, hers wins and we say so out loud.
3. **Evidence strength is always visible.** Every claim in the product carries a tier. No claim appears without one.
4. **The plan is designed to be revised.** Re-planning is a first-class, non-punitive action, not a failure state. There are no streaks.
5. **Nothing is inferred and acted on silently.** Every recommendation shows its reason in one sentence: *"Matched because X and Y."*
6. **Biology is optional, granular, deletable, and never determinative.** The product must be fully valuable to a user who shares nothing about her cycle.
7. **Small surface, high quality.** Four sections. A tool library we can defend line by line. No feature ships without an evidence tier and a reason-for-match rule.

### 3.4 What this product is not

Say these out loud, in the deck and internally:

- **Not a cycle tracker.** We read cycle data; we do not compete on logging it. We should *import* from Flo/Apple Health/Oura rather than rebuild it.
- **Not a mental-health app.** No diagnosis, no therapy, no mood disorder screening. We have referral boundaries and we enforce them.
- **Not an AI companion.** The creature does not talk in first person, does not have a relationship with her, cannot be neglected, and does not simulate care.
- **Not a habit tracker.** No streaks. No chains. Missing days is expected and designed for.
- **Not a content library.** The tool library is small and closed, not infinite and browsable. Every tool must earn its place.
- **Not a medical device.** No diagnostic claims, no treatment claims. This constrains marketing copy — see doc 04 §7.

---

## 4. The creature — resolving the open decision

Your one-pager ends: *"Open decision: which creature system to build. It will shape the app's architecture."* Here is the resolution.

### 4.1 The tension

The creature is your strongest asset for **traction** and your biggest risk to **credibility**. Shareable visual identity is what makes consumer wellness products spread — it is why Co-Star, Finch, and Spotify Wrapped travel. But a cast of cute phase-creatures (Ember, Sprout, Mallow) signals *"this is a cute app"* to a 31-year-old sitting her CFA Level II, and it quietly encodes the exact biological determinism we rejected in §2.1 — *you become a different being each phase*.

### 4.2 **[Decision]** One creature. Continuous identity. Shifting expression.

| Property | Decision |
|---|---|
| Number | **One**, chosen at onboarding, permanent |
| What changes | Its **expression** — form, openness, clarity of core, halo, hue — rendered from her actual logged state |
| What drives it | Energy, focus, stress, sleep, and cycle day *if shared*. Four inputs, not one. |
| What it is | A **data visualization with a soul**. A mirror, per your own core principle. |
| What it is not | A pet. It is never hungry, never sad at you, never neglected, has no level, no streak, no needs |
| Voice | **None.** It never speaks in first person. The app speaks; the creature shows. |
| Phase relationship | Phase is one of several inputs to hue and texture — *never* a transformation into a different character |

### 4.3 Why this is the right call

- It keeps your core principle literally true: **the creature is the mirror.** A mirror does not become a different mirror on day 19.
- It is **honest by construction.** The creature cannot over-claim, because it is a rendering of her inputs, not an interpretation of them.
- It stays **shareable** — a generative, beautiful, personal artifact is more shareable than a cartoon mascot, and it ages with the user instead of against her.
- It **avoids the AI-companion positioning** we rejected, while keeping all the warmth.
- It resolves the architecture question: you build **one parametric renderer**, not a character production pipeline. That is weeks, not quarters.

The `maia` creature work you made is not wasted — it becomes the **visual DNA** (palette, softness, organic form language) of the single parametric creature. Ember/Sprout/Mallow become *expressions*, not *characters*.

### 4.4 Naming **[Needs you]**

You have three names in play. My read:

| Name | Assessment |
|---|---|
| **Cadence** | Best conceptual fit — *your own rhythm, not an imposed one*. **Serious trademark risk:** Cadence Design Systems is a large public software company; there are also Cadence-branded health and cycling products. Requires clearance before any spend. |
| **maia** | Warm, but crowded — multiple Maia/Maya health, fertility, and AI products exist. Soft positioning for a user who wants rigor. |
| **METHOD** | Clean tone, but generic, unsearchable, and already a major consumer brand (soap). Not ownable. |

I built the prototype under **Cadence** because it is your V2 and I am not going to rename your product uninvited. **Get a trademark search before you spend a dollar on it.** If it clears, keep it. If not, the lead alternative I would put forward is **Throughline** — the thread connecting goal → capability → method → action, and the continuity of self across phases. It is distinctive, ownable, and says the right thing.

---

## 5. The wedge: one initial use case

**[Decision]** Launch against **one** window, not all five.

> **CFA Level I candidates, December or February sitting.**

Why this one:

- **Dense, reachable, self-identified communities** (r/CFA ~200k, 300 Hours, AnalystForum, Discord study groups, LinkedIn cohorts). Women are a minority of candidates (~40% of Level I registrants), underserved, and vocal.
- **Brutally dated.** One exam, one date, a published curriculum we can map to capabilities.
- **Long runway.** 10–20 weeks of preparation = 2–5 cycles = enough data for real individual-level patterns.
- **Binary, verifiable outcome.** Pass rates give us the only claim that matters.
- **High willingness to pay.** Candidates routinely spend $300–1,500 on prep materials. A $15/mo tool is a rounding error in that budget.
- **The content is bounded.** Ten curriculum topics, each classifiable as heavy/light cognitive load. We can build the goal→capability map for this one domain properly, by hand, in a week.

**The first use case, end to end:**

> It is Thursday, week 3 of 11. She opens the app and rates energy 1, focus 3, stress 5. The app does not tell her to push through, and it does not tell her it is her luteal phase. It says: *"Two-minute reset — matched because stress is 5 of 5. Then the recall session below keeps your week on track."* She does the reset, does a 25-minute retrieval session instead of the 50-minute Quantitative Methods block she had planned, rates it 4 of 5, and the app moves the heavy Quant blocks to Friday and Saturday — *"cycle days 10 and 11, when your focus runs higher in your data"* — while telling her she is still on pace for 4 March.

Every element of that is in your V2 prototype already. That is the product. Everything else is support structure.

### 5.3 The post-goal problem

She passes the exam. Does she churn?

Partly, and that is fine — but the design answer is the **operating manual** (§3.2). At the end of a window the product produces a durable artifact: *"Here is what twelve weeks of your data says about how you work."* That artifact is (a) the strongest shareable object we will ever produce, (b) the reason to start a second window inside the same app, and (c) the thing a competitor cannot clone, because it is made of her history with us.

**Target:** ≥35% of users who complete a window start a second goal within 60 days.

---

## 6. Positioning statement

> For **women preparing for something that has a date and a judge**,
> who are **allocating finite capacity against a fixed deadline**,
> **Cadence** is a **development system**
> that **turns one goal into capabilities, matches each to a vetted method, and learns from her own data which conditions produce her best work.**
> Unlike **cycle-syncing apps that prescribe behavior by phase, or productivity apps that assume constant capacity**,
> Cadence **treats her biology as one input among several, shows the strength of evidence behind every claim, and lets her own data overrule the literature.**

---

## 7. Differentiation, ranked by durability

| Moat | Strength | Why |
|---|---|---|
| **Accumulated personal model** | Strongest | After 12 weeks her pattern data has no export path to a competitor. Switching cost compounds weekly. |
| **Evidence-tiered content system** | Strong | Not the content — the *discipline*. Competitors cannot adopt it without abandoning the over-claims that drive their installs. |
| **Goal→capability maps per domain** | Medium–strong | Hand-built, domain-specific, hard to fake. Each new domain is defensible work. |
| **Outcome evidence** | Medium, compounding | "Pass rate among users who completed ≥8 weeks" is a claim nobody else in this category can make. |
| **Brand trust with a sceptical user** | Medium | Our user has been burned by wellness marketing. Being the one that *doesn't* over-claim is a position you can hold for years. |
| **Creature as visual IP** | Medium | Distinctive and shareable, but visually imitable. Valuable for acquisition, weak as a moat. |
| UI, tool library contents | Weak | Copyable in a quarter. Do not plan around these. |

---

## 8. Risks to the thesis

| Risk | Severity | Mitigation |
|---|---|---|
| **Her cycle genuinely doesn't predict anything for most users** | High | This is a real possibility and we must survive it. The product is designed so biology is one of four inputs. If it is null for her, we say so — *"no reliable pattern yet, and that is a finding"* — and the energy/focus/stress/sleep layer still carries the product. **Pre-commit to this outcome being acceptable before you run the data.** |
| Wedge too narrow to be a business | Medium | CFA is the beachhead, not the market. The architecture is domain-agnostic; adding CPA, bar, USMLE, marathon is a content exercise. |
| User churns at goal completion | Medium | §5.3 operating manual + second-goal motion. Measure it from week one. |
| Regulatory: cycle data, FemTech scrutiny, post-*Dobbs* US risk | High | Doc 04 §7. Data minimization, on-device where possible, no third-party analytics on cycle fields, user-initiated hard delete. Treat this as a feature, market it. |
| Creature reads juvenile to the target user | Medium | Resolved in §4.2 — abstract, parametric, voiceless. **Test this specifically in week-one user research.** |
| Honesty is a bad growth strategy vs. competitors who over-claim | Medium | Real tension. Accept slower install growth for higher retention and a defensible brand. The metric to watch is D30, not D1. |

---

## 9. What to validate first

Before building beyond the prototype, five questions in this order:

1. **Does the allocation problem land?** Show 12 CFA candidates the Today screen. Does *"matched because energy is 5 and focus is 4, and Quantitative Methods is the heaviest item this week"* produce recognition or a shrug?
2. **Will she log three numbers a day for eight weeks?** Everything downstream depends on this. Run it as a manual concierge study with a spreadsheet before building anything.
3. **Does the honest framing read as credible or as weak?** Test the "research says effects are small and inconsistent; your own pattern leads" copy directly against a competitor's confident phase prescription. This is the single highest-value copy test in the product.
4. **Does the creature help or hurt?** A/B the Today screen with and without it, on the target user, not on friends.
5. **Does anyone pay $15/month?** Price before you build billing — a Stripe link and a landing page is enough.

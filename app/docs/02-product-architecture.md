# 02 · Product Architecture
### How goals, capabilities, tools, biology and personalization connect

---

## 1. The core chain

```
GOAL ──► CAPABILITIES ──► METHODS ──► SESSION ──► OUTCOME ──► PATTERN
 │          (what she       (vetted     (the       (rating,    (what
 │           needs to        tools)      doing)     result)     holds
 │           be able to                                         true
 │           do)                                                for her)
 │                                                                 │
 └─────────────────────── re-weights matching ◄────────────────────┘
```

Read it as a loop with one deliberate asymmetry: **everything flows down from the goal, and everything that comes back up changes only the weights — never the methodology.** This is the single most important architectural constraint in the product, and §7 explains why it also governs where AI is allowed to operate.

---

## 2. Layer 1 — Goal

### 2.1 Structure

A goal is not a wish. To enter the system it must have four fields:

| Field | Required | Example | Why |
|---|---|---|---|
| Statement | Yes | "Pass CFA Level I" | Identity anchor |
| Date | Yes | 4 March | Makes allocation a real problem with a real answer |
| Verifier | Yes | Exam result | Prevents self-graded goals that drift |
| Volume estimate | Yes | ~300 study hours | Converts the goal into a weekly budget |

**[Decision]** We refuse undated goals at onboarding. "Be a better leader" cannot be allocated against, cannot be re-planned, and cannot be proven. If she arrives with one, we run a short **goal-shaping** flow that converts it into a dated proxy — *"Lead the Q2 planning offsite on 14 April"* — or we tell her honestly that the product will not help her much yet. Refusing a user is cheaper than a 3-week churn.

### 2.2 Goal set

**One primary, at most one secondary.** The V2 prototype has this right — Pass CFA Level I (primary) and Half marathon in April (secondary). Three or more goals means no allocation decision can be made, because everything is a priority. The UI should make adding a third feel like a tradeoff, not an addition.

---

## 3. Layer 2 — Capabilities

### 3.1 What a capability is

The bridge nobody builds. A **capability** is a trainable condition or skill that, if improved, measurably advances the goal. It sits between the ambition and the exercise.

```
GOAL         Pass CFA Level I
               │
  ┌────────────┼────────────┬─────────────────┬──────────────┐
  ▼            ▼            ▼                 ▼              ▼
Sustained   Durable     Volume           Stress         Plan
attention   retention   adherence        regulation     recovery
(50-min     (recall     (hit weekly      (perform       (return
 blocks)     under       hours under      under          after a
             delay)      fatigue)         time           missed
                                          pressure)      week)
  │            │            │                 │              │
  ▼            ▼            ▼                 ▼              ▼
Deep focus  Retrieval   If-then plan     Two-minute     Setback
block       practice    builder          reset          reset
```

### 3.2 The capability library

Capabilities are **shared across domains**; goals are not. This is what makes the architecture scale. "Sustained attention" serves CFA, thesis-writing and a fundraise alike. We build ~14 capabilities once; each new domain is a *mapping exercise*, not new product.

| # | Capability | Domain | Serves goals of type |
|---|---|---|---|
| C1 | Sustained attention | Cognitive performance | Exam, academic, deep-work |
| C2 | Durable retention | Learning science | Exam, academic |
| C3 | Task initiation | Behavioral science | All |
| C4 | Volume adherence | Behavioral science | All |
| C5 | Plan recovery | Behavioral science | All |
| C6 | Stress regulation | Psychology | All |
| C7 | Emotional regulation | Psychology | Career, leadership |
| C8 | Cognitive restructuring | Psychology (CBT) | All |
| C9 | Self-compassion after setback | Psychology | All |
| C10 | Sleep protection | Biology + behavior | All |
| C11 | Physical load management | Biology + behavior | Athletic, all |
| C12 | Decision quality under pressure | Cognitive performance | Career, venture |
| C13 | Communication under scrutiny | Career skill | Career, venture |
| C14 | Energy allocation across a cycle | Biology + behavior | All (optional layer) |

### 3.3 How capabilities are assigned

**Not by AI.** By a hand-authored map per goal type, scored 0–3 for relevance:

```
goal_type: "professional_certification/CFA_L1"
capabilities:
  C2 durable_retention:    3   # primary
  C1 sustained_attention:  3   # primary
  C4 volume_adherence:     3   # primary
  C6 stress_regulation:    2
  C5 plan_recovery:        2
  C10 sleep_protection:    2
  C9 self_compassion:      1
  C14 energy_allocation:   1   # only if biology sharing is on
```

Onboarding shows her the derived capabilities and **lets her adjust the weights**. This is a trust moment: she sees the machinery, and the machinery is legible.

---

## 4. Layer 3 — Methods (the tool library)

### 4.1 Tool schema

Every tool is a structured object. No tool enters the library without every field populated — this is the enforcement mechanism for the evidence discipline in doc 03.

```yaml
id: deep_focus_block
name: Deep focus block
category: cognitive_performance
duration_min: 50
capabilities: [C1, C4]
evidence_tier: 3            # 1-4, see doc 03 §3
evidence_note: >
  Distraction-free blocked work outperforms interrupted work on
  complex tasks. Effect well supported; optimal block length is not.
what_it_is: >
  One task, one window, phone out of reach, until the clock ends.
why_it_works: >
  Task-switching carries a reconfiguration cost; protecting a block
  removes the cost rather than trying to absorb it.
preconditions:
  energy_min: 3
  focus_min: 3
  stress_max: 4
  requires_free_block_min: 50
contraindications:
  - stress >= 5           # route to regulation first
  - sleep_hours < 5       # effectiveness collapses; offer shorter block
match_reasons:            # templates for the one-line explanation
  - "energy is {energy} and focus is {focus} of 5"
  - "{topic} is the heaviest item on this week's plan"
outcome_measure: post_session_focus_rating   # 1-5
adaptation:
  if_rated_below: 3
  after_n_times: 3
  then: demote_and_offer [focus_sprint_25, two_minute_reset]
```

### 4.2 The launch library — 12 tools

**[Decision]** Twelve, not sixty. Each one defensible, each one with a measurable outcome. A small library that works beats a large library that browses.

| Tool | Cap. | Dur. | Tier | Outcome measure |
|---|---|---|---|---|
| Deep focus block | C1, C4 | 50m | 3 | Post-session focus 1–5 |
| Focus sprint | C1, C3 | 25m | 3 | Post-session focus 1–5 |
| Retrieval practice | C2 | 25m | **4** | Recall accuracy, self-scored |
| Spaced review queue | C2 | 15m | **4** | Items retained at interval |
| Interleaved problem set | C2 | 30m | 3 | Accuracy vs. blocked practice |
| If-then plan builder | C3, C4 | 5m | **4** | Planned action completed y/n |
| Two-minute reset | C6 | 2m | 2 | Pre/post stress delta |
| Physiological sigh set | C6 | 3m | 2 | Pre/post stress delta |
| Worry postponement | C6, C8 | 10m | 3 | Intrusive-thought frequency |
| Thought record | C8 | 10m | **4** | Belief rating pre/post |
| Setback reset | C9, C5 | 5m | 3 | Return-to-plan within 48h |
| Weekly re-plan | C5, C4 | 10m | 2 | On-pace status maintained |

Tier 4 = strongest evidence. Note that four of the twelve are tier 4, and **we lead with those** — retrieval practice and implementation intentions are among the best-replicated findings in applied psychology, and they are exactly what she is not doing.

### 4.3 Capability → tool matrix

| | C1 | C2 | C3 | C4 | C5 | C6 | C8 | C9 |
|---|---|---|---|---|---|---|---|---|
| Deep focus block | ● | | | ○ | | | | |
| Focus sprint | ● | | ○ | | | | | |
| Retrieval practice | | ● | | | | | | |
| Spaced review | | ● | | ○ | | | | |
| Interleaved set | | ● | | | | | | |
| If-then builder | | | ● | ● | ○ | | | |
| Two-minute reset | ○ | | | | | ● | | |
| Physiological sigh | | | | | | ● | | |
| Worry postponement | ○ | | | | | ● | ○ | |
| Thought record | | | | | | ○ | ● | ○ |
| Setback reset | | | | | ● | | ○ | ● |
| Weekly re-plan | | | | ● | ● | | | |

● primary · ○ secondary

---

## 5. Layer 4 — Matching

### 5.1 **[Decision]** Transparent rules, not a model

At launch the recommender is a **deterministic scoring function**. Not because ML could not do better eventually, but because:
- every recommendation must produce a *true* one-line reason, and a rules engine can always state its reason honestly;
- with <10k users there is not enough data to train anything that beats hand-written rules;
- a rules engine cannot silently learn a biologically deterministic policy, which is our central product risk.

### 5.2 The scoring function

For each tool *t*, at request time:

```
score(t) =  w1 · capability_relevance(t, active_goal)      // 0-3, from the goal map
          + w2 · state_fit(t, today_checkin)               // 0-3, preconditions
          + w3 · plan_need(t, week_plan)                   // 0-3, what's behind
          + w4 · personal_efficacy(t, user_history)        // -2..+3, her own ratings
          + w5 · time_fit(t, available_minutes)            // 0-2
          - w6 · recency_penalty(t)                        // avoid monotony
          - w7 · contraindication(t, today_checkin)        // hard gate, -∞ if tripped

Launch weights: w1=1.0  w2=1.2  w3=1.0  w4=1.5  w5=0.8  w6=0.3
```

**`w4` is the highest weight.** Her own measured results with a tool outrank the literature's opinion of it. That is principle 2 from doc 01, expressed as a number. It is also the mechanism by which the product becomes *hers* and the switching cost compounds.

### 5.3 Hard gates (evaluated before scoring)

```
IF stress = 5           → regulation tool first, work tool second. Always.
IF sleep < 5h           → no 50-min blocks. Offer 25-min, state why.
IF 3+ days missed       → surface Setback reset + Weekly re-plan. Suppress "behind" framing.
IF crisis language      → exit the recommender entirely. Route to resources. (doc 04 §6)
```

The stress=5 gate is visible in your V2 prototype — the Two-minute reset appearing above the work tool. Keep it. It is the clearest demonstration in the product that the system is on her side.

### 5.4 The reason string

Every recommendation renders exactly one sentence, assembled from the two or three highest-contributing terms:

> *"Matched because energy is 5 and focus is 4 of 5, and Quantitative Methods is the heaviest item on this week's plan."*

**Rule: if the system cannot produce a true reason sentence, it does not recommend.** A recommendation without a reason is forbidden at the API level, not just in design review.

---

## 6. Layer 5 — Personalization and biology

### 6.1 Three layers, as you specified

| Layer | Contents | Source | Required? |
|---|---|---|---|
| **Individual context** | Goal, deadline, weekly hours, available blocks, topic weights, preferences | Onboarding + plan | Yes |
| **Behavioral** | Energy / focus / stress check-ins, session completions, post-session ratings, re-plan events, tool responses | Daily use | Core — the product needs this |
| **Biology** | Cycle day & phase, symptoms, sleep hours, sleep quality, life stage | Voluntary; import or manual | **No — fully optional** |

### 6.2 **[Decision]** Biology is never a sole cause

Hard architectural rule, enforced in the insight generator:

> **The system may never generate a recommendation or insight in which cycle phase is the only variable.** Phase may appear as a correlate, alongside at least one behavioral or contextual variable, and only after the individual-pattern threshold in §6.3 is met.

Forbidden output: *"You're in your luteal phase, so take it easy today."*
Permitted output: *"Focus averaged 3.9 on days 8–14 against 3.1 on other days, in 3 of 3 cycles. Research on cycle effects is mixed, so this is your pattern rather than a general rule. Want to front-load the heavy blocks there?"*

The difference is not tone. It is: a sample size, a comparison, a confidence qualifier, an honest statement of the general evidence, and a question rather than an instruction.

### 6.3 Individual-pattern thresholds

Before any personal pattern is shown to the user it must pass:

| Gate | Threshold |
|---|---|
| Observations | ≥ 20 check-ins total |
| Cycles covered | ≥ 2 complete cycles (3 before any phase claim is called "consistent") |
| Effect size | ≥ 0.5 points on the 1–5 scale |
| Consistency | Direction holds in ≥ 2 of 3 cycles |
| Confound check | Not explainable by day-of-week or workload alone |

Fails a gate → it is a **Hypothesis to test** (tier 1), not a pattern. The UI is explicit about which: your V2 prototype's three-mark legend (filled ● *Your data* / hollow ○ *Research* / dashed ◌ *Hypothesis to test*) is the correct expression of this and should be kept exactly as designed.

### 6.4 Insight structure

Every insight, per your one-pager, is three parts plus a response:

```
WHAT WE NOTICED      Observed pattern, with n and effect size
WHAT IT MIGHT MEAN   Mechanism, labelled with its evidence tier
SOMETHING TO TRY     One concrete, small experiment

RESPONSE             "This feels like me" / "Hadn't thought of that" / "Not me"
```

Her response is **data**, not a dismissal. "Not me" down-weights that insight family for her and is logged as a signal — if 40% of users reject an insight type, the insight type is wrong, not the users.

### 6.5 Adaptation when something is not working

| Signal | Threshold | Response |
|---|---|---|
| Tool rated ≤2 | 3 times | Demote for her; offer two alternatives in the same capability |
| Capability flat | 3 weeks | Surface it: *"Attention hasn't moved. Want to change approach?"* |
| Check-ins lapse | 5 days | **One** gentle re-entry. Never a guilt message. Never a streak-broken notification. |
| Behind on plan | 2 weeks | Auto-offer Weekly re-plan with three honest options — including *"keep as is, you're one block behind, recoverable in week 5"* |
| Insight rejected | 2 times, same family | Suppress family for 60 days |

---

## 7. System components and the AI boundary

| Component | Responsibility | AI allowed? |
|---|---|---|
| User profile | Goals, deadlines, preferences, consent flags | No |
| Goal engine | Goal → capabilities → weekly plan → pace | No |
| Tool library | Vetted methods, evidence tiers, preconditions | **No — human-authored, reviewed, versioned** |
| Recommender | Scoring function + hard gates | No (rules at launch) |
| Pattern engine | Statistics over her logs, threshold gates | No — statistics, not inference |
| Knowledge base | Claims, tiers, citations | **No — human-curated** |
| **Narration** | Phrasing the reason, the insight, the re-plan options | **Yes, bounded** |
| **Summarization** | End-of-window operating manual, weekly digest | **Yes, bounded** |
| Analytics | Product and outcome metrics | N/A |

### 7.1 The rule

> **AI never decides what is true or what to recommend. AI only phrases what the rules engine has already decided.**

Implementation: the LLM is called with a structured payload — the selected tool, the reason terms, the evidence tier, the numbers — and a system prompt that forbids introducing any claim not present in the payload. Output passes a validator that rejects any response containing a causal claim, a number, or a tool name not in the input. Failed validation falls back to the template string.

This is the difference between a product that is wrong 2% of the time in a way you cannot detect, and one that is wrong 0% of the time about facts and occasionally stilted in tone. For a product handling reproductive-health data and performance advice, that trade is not close.

---

## 8. Data model (core entities)

```
User            id, created_at, consent_flags{}, locale, deleted_at
Goal            id, user_id, statement, type, target_date, verifier,
                volume_estimate, priority(primary|secondary), status
CapabilityLink  goal_id, capability_id, weight(0-3), source(map|user)
Plan            id, goal_id, week_index, items[], status
PlanItem        id, plan_id, tool_id, topic, target_count, completed_count,
                scheduled_day, load(heavy|light)
CheckIn         id, user_id, date, energy, focus, stress,
                sleep_hours?, cycle_day?, symptoms[]?       ← nullable = optional
Session         id, user_id, tool_id, plan_item_id?, started_at, ended_at,
                completed, outcome_rating, note?
Insight         id, user_id, tier(1-4), family, body{noticed,means,try},
                n_observations, effect_size, shown_at, response?
ToolEfficacy    user_id, tool_id, n, mean_rating, last_used  ← drives w4
BiologyConsent  user_id, cycle:bool, symptoms:bool, sleep:bool,
                granted_at, revoked_at, retention_days
```

**Note the nullability of every biology field.** The schema itself enforces that the product works without them. A `CheckIn` with `cycle_day = NULL` is a complete, first-class record, not a degraded one.

---

## 9. Information architecture

**Four sections.** The V2 prototype uses three (Today / Goals / Tools); the pattern work needs its own home rather than living at the bottom of Today.

| Section | Question it answers | Primary objects |
|---|---|---|
| **Today** | What should I do right now? | Check-in, matched tool, priority, creature |
| **Goals** | Am I going to make it? | Goal, pace, week plan, re-plan |
| **Toolkit** | What methods do I have? | Library by capability, evidence, her results |
| **Patterns** | What's true about how I work? | Creature, cycle chart, tiered insights, data controls |

Dropped from the one-pager's five: **"Girl Talk."** A social/community surface is a separate product with its own moderation, safety and liability burden, and it will consume the team. **[Decision]** Not at launch. Revisit after retention is proven.

---

## 10. User journeys

### 10.1 Onboarding (≤4 minutes)

```
1  Goal        statement → date → verifier → volume      [required]
2  Capabilities  derived, shown, adjustable               [trust moment]
3  Capacity    hours/week, which days, longest free block [required]
4  Biology     explicit, granular, skippable, with the
               honest line: "this is optional and the
               product works fully without it"            [optional]
5  First check-in → first matched tool → do it now        [activation]
```

**Activation metric:** completed first session within 24h of install. Not "signup."

### 10.2 Daily loop (90 seconds to value)

```
Open → 3 taps (energy/focus/stress) → matched tool + reason
     → start session → do the work → rate 1-5
     → "logged, added to your plan, adjusts what gets matched next"
```

### 10.3 Weekly loop

```
Sunday → pace status → three re-plan options with honest consequences
       → she chooses → plan updated
```

### 10.4 Cycle-length loop (every ~28 days, once thresholds met)

```
New pattern available → three-part insight with evidence tier
                      → her response → weights adjusted
```

### 10.5 Window-end

```
Goal date reached → outcome logged → operating manual generated
                  → share artifact → next goal prompt
```

---

## 11. What the prototype demonstrates

`app/prototype/index.html` implements this architecture end to end with realistic seeded data:

- the full goal → capability → tool chain, visible in the Goals screen;
- live rule-based matching with a generated reason string that changes as she changes her check-in;
- the stress=5 hard gate (set stress to 5 and watch the regulation tool take priority);
- a real session timer with pre-commitments, rating, and the rating feeding back into `ToolEfficacy`;
- the three-tier evidence system rendered as a legend, as dots, and as insight cards;
- the parametric creature reading from actual check-in state;
- the weekly re-plan with three honest options;
- data controls, including deleting biology data and watching the UI degrade gracefully rather than break.

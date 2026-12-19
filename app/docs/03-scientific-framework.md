# 03 · Scientific Framework
### What knowledge supports each tool, and how evidence becomes a feature

> **Citation discipline.** Below I name findings and research programmes I am confident are correctly characterised, and I name the researchers you already identified. I have deliberately **not** invented study-level specifics (sample sizes, years, effect sizes for named trials). Every claim marked **[VERIFY]** needs a real citation pulled and checked by a human before it ships in-product. Your V2 prototype contains a line — *"A 2023 randomized trial found five minutes a day of this kind of breathing improved mood"* — which is the kind of specific claim that must be sourced or removed before launch. This is exactly the discipline the product is selling, so it has to start internally.

---

## 1. Why this document exists

The product's central promise is that it is honest about what is known. That promise is only as good as the process behind it. This document defines:

1. the **evidence tiers** and what qualifies for each;
2. the **source disciplines** and what we take from each;
3. the **translation rules** that turn a finding into a tool;
4. the **claims register** — the complete list of things the app is allowed to assert;
5. the **cycle-and-cognition position**, which is the most consequential scientific call in the product;
6. the **review process**.

---

## 2. The problem with "science-backed"

Every competitor says "science-backed." The phrase is worthless because it is unfalsifiable and uniform — it does not distinguish the testing effect (one of the most replicated findings in cognitive psychology) from a single small trial of a breathing technique.

**[Decision]** We make evidence strength a **visible, per-claim, four-level UI primitive**. Not a page. Not a footer. A property of every statement, rendered everywhere that statement appears.

This is the product's hardest-to-copy asset, because adopting it requires a competitor to publicly downgrade their own claims.

---

## 3. The evidence tier system

### 3.1 Four tiers

| Tier | Name | Bar | UI mark |
|---|---|---|---|
| **4** | Established | Replicated across independent labs, multiple populations; meta-analytic or review-level support; effect robust to moderators | ●●●● |
| **3** | Well supported | Multiple good studies agree on direction; effect size or boundary conditions still debated | ●●●○ |
| **2** | Promising | Small or few trials, or strong theory with limited direct test; plausible mechanism | ●●○○ |
| **1** | Hypothesis | Mechanistically plausible, not directly tested for this use; or an individual pattern below threshold | ●○○○ (dashed) |

### 3.2 Tier 4 is rare and we keep it rare

If more than roughly a third of the library is tier 4, the scale has been inflated and the whole system loses meaning. Four of twelve launch tools are tier 4 and that is the ceiling.

### 3.3 The three evidence *sources* — distinct from tiers

Tiers describe strength. **Sources** describe origin, and the product displays both. This is the structure already present in your V2 prototype's legend and it is correct:

| Mark | Source | Means |
|---|---|---|
| ● filled | **Your data** | Computed from her own logs; passed the §6.3 thresholds in doc 02 |
| ○ hollow | **Research** | A general finding from the literature, with its tier |
| ◌ dashed | **Hypothesis to test** | Not established and not yet her pattern — an experiment to run |

**The ordering rule:** when her data and the research disagree, her data is shown first and the research is shown as context. Never the reverse. The app says, in effect: *the literature is the prior, you are the evidence.*

---

## 4. Source disciplines

### 4.1 Behavioral science and habit formation

**Taken:** implementation intentions (Gollwitzer) — if-then plans reliably close the intention–action gap across many domains and are among the most robust applied findings in the field. Habit formation as context-dependent repetition (Wendy Wood) — behaviour becomes automatic through stable cues and repetition, not through motivation. Goal-setting theory (Locke & Latham) — specific, difficult, accepted goals outperform vague ones.

**Tools:** If-then plan builder (tier 4), Weekly re-plan, Volume adherence structures.

**Rejected:** the "21 days to form a habit" claim (false), and streak mechanics. Wood's own work implies that *context stability* matters more than unbroken repetition, which is a direct argument against streaks for a user whose capacity varies.

### 4.2 Learning science

**Taken:** the testing effect / retrieval practice (Roediger & Karpicke and a very large subsequent literature) — retrieving information strengthens retention more than re-studying it. This is as close to settled as applied cognitive psychology gets. Spacing effect — distributed practice beats massed practice for durable retention. Interleaving — mixing problem types improves discrimination and transfer, though it feels worse during learning.

**Tools:** Retrieval practice (tier 4), Spaced review queue (tier 4), Interleaved problem set (tier 3).

**Product consequence:** this is the highest-value, lowest-controversy content in the product. Our user is re-reading her notes. Simply getting her to do retrieval practice instead will measurably change her outcome. **Lead with this.**

**Rejected:** learning styles (visual/auditory/kinaesthetic). No support. Must never appear.

### 4.3 Cognitive psychology — attention and task-switching

**Taken:** switching between tasks carries measurable reconfiguration costs; complex work suffers disproportionately from interruption. Well established in direction.

**Tools:** Deep focus block (tier 3), Focus sprint (tier 3).

**Careful here:** the *direction* is tier 4, the *prescription* is not. There is no good evidence for 25 minutes over 50, or for any specific Pomodoro ratio. **[Decision]** We present block length as a personal parameter to be discovered from her ratings, not as a scientific recommendation. The tool is tier 3 and the description says so.

**Rejected:** "the average attention span is 8 seconds" and similar viral statistics. Fabricated.

### 4.4 Stress, arousal and regulation

**Taken:** paced breathing with extended exhale shifts autonomic balance and reduces acute felt arousal; the short-term physiological direction is reasonably supported. Cognitive reappraisal is among the better-supported emotion-regulation strategies (Gross's process model).

**Tools:** Two-minute reset (tier 2), Physiological sigh set (tier 2), Worry postponement (tier 3).

**[VERIFY]** before shipping: specific claims about single-session effect sizes for brief breathing protocols. The honest framing — which your V2 prototype already uses well — is *"effects of a single two-minute session are smaller and less studied."* Keep that register.

**Rejected:** "breathwork rewires your nervous system." Not a claim we can support.

### 4.5 CBT and cognitive restructuring

**Taken:** Beck's cognitive model and the thought-record technique — identifying, examining and revising automatic thoughts. Strong evidence base in clinical contexts; we are applying it **sub-clinically** to performance-related thinking, which is a weaker but reasonable extension.

**Tools:** Thought record (tier 4 as a clinical technique; **labelled tier 3 in our non-clinical application** — an honesty adjustment we should make explicitly).

**Boundary:** a thought record is not therapy. The app must say so, and the crisis routing in doc 04 §6 must be live before this tool ships.

### 4.6 Self-compassion and sustainable performance

**Taken:** Neff's self-compassion construct; self-compassion is associated with greater, not lesser, motivation and with faster return to behaviour after a lapse. Bandura's self-efficacy — belief in capability predicts persistence and is built primarily through mastery experience.

**Tools:** Setback reset (tier 3).

**Product consequence:** Bandura gives us the design rule for the whole product — **mastery experience is the strongest source of self-efficacy**, so the product's job is to manufacture frequent small completions, not to deliver encouragement. This is why the daily loop ends in a completed session, and why there is no motivational copy anywhere in the app.

### 4.7 Emotion and interoception

**Taken:** Barrett's theory of constructed emotion — emotional experience is constructed from physiological signal plus context and concept; granularity of emotional vocabulary is associated with better regulation.

**Product consequence:** this is the intellectual justification for the check-in itself. Rating energy/focus/stress is *emotional granularity training* as much as it is data collection. That is a genuinely good second-order benefit and worth saying in the product.

### 4.8 Sleep

**Taken:** sleep restriction degrades sustained attention and working memory; this is robust and large. Among the best-supported links between a daily variable and cognitive performance available to us.

**Product consequence:** sleep is a **stronger and better-evidenced predictor of her cognitive capacity than cycle phase is.** This matters strategically: if we are going to have one biological variable drive allocation, the evidence says it should be sleep. Cycle is the differentiating feature; sleep is the one most likely to actually work. Build both, weight accordingly, and let her data arbitrate.

### 4.9 Menstrual cycle and cognition — the central call

**The state of the evidence, stated honestly:**

- Systematic reviews and meta-analyses of menstrual cycle effects on cognitive performance find effects that are **small, inconsistent in direction across studies, and frequently non-significant**. Methodological quality in this literature is uneven; many studies are small, use varied phase-determination methods, and do not confirm phase hormonally.
- **Between-individual variation substantially exceeds average within-cycle variation** for most cognitive measures. A population average tells you very little about any given woman.
- Symptom experience — pain, sleep disruption, mood change — is real, well documented, varies enormously between individuals, and has obvious performance consequences. **The route from cycle to performance runs largely through symptoms and sleep, not through a direct hormonal effect on cognition.**
- Premenstrual symptom severity varies widely; a minority of women experience severe, clinically significant disruption. For them the effect is large and real.

**[Decision] — the position:**

> Population-level cycle-phase prescriptions are not supported by the evidence and we will not make them. Individual-level cycle patterns are sometimes real, sometimes large, and discoverable from her own data. **We build the instrument, not the prescription.**

And critically:

> **A null result is a valid, valuable product output.** If 12 weeks of her data shows no cycle relationship, the app says so plainly: *"No reliable cycle pattern in your data so far. That's a real finding — plenty of women don't have one."* Competitors cannot say this. It is simultaneously the most honest and the most reassuring thing in the product.

This is the single most important paragraph in this document. It is also the one most likely to be eroded by growth pressure, because confident phase prescriptions convert better. **Write it into the company's product principles and defend it.**

### 4.10 Life stages beyond the menstrual cycle

The one-pager anticipates adolescence, pregnancy, postpartum, perimenopause. Evidence quality and risk differ sharply by stage, and the regulatory exposure of pregnancy and postpartum is materially higher.

**[Decision]** Menstrual cycle only at launch. **Perimenopause second** — it is underserved, the users are high-income, the symptom burden is large and well documented, and the goal-pursuit framing fits. Pregnancy and postpartum require clinical review and are a separate product decision. Adolescence last, if ever (doc 01 §1.3).

---

## 5. Translation rules — from finding to feature

A research finding may become a tool only if it passes all six:

| # | Rule | Test |
|---|---|---|
| 1 | **Actionable in a session** | Can she do it in 2–50 minutes, today, unaided? |
| 2 | **Measurable outcome** | Is there a rating or count that tells us whether it worked for her? |
| 3 | **Mapped to a capability** | Does it serve at least one capability in a goal map? |
| 4 | **Honest tier** | Assigned by review, defensible to a sceptical scientist |
| 5 | **Safe out of context** | No harm if she uses it when she shouldn't; no contraindication we can't gate |
| 6 | **Explicable in two sentences** | *What it is* and *why it works*, in plain language, without over-claiming |

Fails any → it goes in the knowledge base as context, not in the library as a tool.

### 5.1 The four-part tool description — fixed format

Every tool detail view, exactly as in your V2 prototype:

```
EVIDENCE      ●●●○  Well supported · 25 min
WHAT IT IS    One or two plain sentences. The procedure.
WHY IT WORKS  The mechanism. Hedged to the tier.
WHAT THE      What the literature actually shows, including its limits.
RESEARCH      Name the limitation if there is one.
SHOWS
YOUR RESULTS  "You've rated this 4.2 average over 9 sessions."
              (appears only after n ≥ 3)
```

The *"Your results"* block is the thing no competitor has, because it requires the whole measurement architecture behind it.

---

## 6. Claims register

**[Decision]** The app maintains a versioned register of every assertion it is permitted to make. Nothing renders in-product that is not in the register. The LLM narration layer (doc 02 §7) validates against it.

```yaml
claim_id: retrieval_beats_restudy
tier: 4
statement_user_facing: >
  Pulling information out of memory strengthens it more than
  re-reading does.
statement_technical: >
  Retrieval practice produces superior long-term retention
  relative to restudy across materials, populations, retention
  intervals and formats.
sources: [ ... ]            # populated by review; REQUIRED before release
limitations: >
  Benefit is smaller at very short retention intervals and
  depends on retrieval success.
used_in: [tool:retrieval_practice, insight_family:study_method]
reviewed_by: ...
reviewed_at: ...
review_due: ...
```

**Register fields are mandatory.** A claim with an empty `sources` array cannot be rendered — enforce this in CI, not in process.

---

## 7. Prohibited outputs

Hard-coded into the narration validator:

| Never | Because |
|---|---|
| Diagnose anything | Not a medical device; illegal in several markets |
| Assert a cycle phase *causes* a performance change | Unsupported at population level |
| Prescribe behaviour by phase alone | doc 02 §6.2 |
| Present a tier 1–2 claim in confident language | Violates the core promise |
| Cite a study that is not in the register | Hallucination risk |
| Use a number the rules engine did not compute | Hallucination risk |
| Imply the product treats a mental-health condition | Regulatory and ethical |
| Say "optimize your hormones" / "cycle syncing" / "hormone hacking" | Marketing language of the category we are differentiating from |

---

## 8. Review process

| Role | Responsibility | When |
|---|---|---|
| **Science reviewer** (PhD, behavioural or cognitive) | Tier assignment, claims register, limitations copy | Every new tool; quarterly re-review |
| **Clinical advisor** (clinical psychologist) | CBT tools, crisis boundaries, referral language | Before CBT tools ship; annually |
| **Women's health advisor** (OB-GYN or reproductive endocrinologist) | Cycle, symptom, life-stage content | Before biology layer ships; annually |
| Product | Translation rules, prohibited-output validator | Every release |

**Minimum before public launch:** one paid science reviewer and one clinical advisor. This is not a nice-to-have — it is the thing that makes the entire positioning credible, and it is cheap relative to its marketing value. Advisory names on the site are themselves an acquisition asset for a sceptical user.

---

## 9. Measuring whether the science works

We claim the tools work. We should check.

| Question | Method | Cadence |
|---|---|---|
| Does tool X improve its own outcome measure? | Within-user pre/post over ≥8 uses | Monthly |
| Does the matcher beat random? | Hold out 10% of recommendations as random; compare ratings | Continuous |
| Do personal patterns replicate? | Split her cycles; does cycle 1–2's pattern hold in 3–4? | Per user, per cycle |
| Do users who follow recommendations do better? | Outcome (pass rate, race completion) vs. adherence | Per window |
| Are we over-claiming? | Audit: sample 100 rendered strings, check each against register | Quarterly |

The last one is the one that will actually protect the company. Schedule it.

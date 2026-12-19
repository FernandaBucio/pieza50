# Cadence — the final product

A development system for women with a deadline.

This folder is the synthesis of the three directions you had in play, resolved into one product: the four foundational documents you asked for, plus a working prototype that implements them.

---

## Start here

| | File | What it is |
|---|---|---|
| 1 | [`docs/01-product-strategy.md`](docs/01-product-strategy.md) | Target user, problem, positioning, differentiation. **Read this first.** |
| 2 | [`docs/02-product-architecture.md`](docs/02-product-architecture.md) | The goal → capability → method → outcome → pattern system |
| 3 | [`docs/03-scientific-framework.md`](docs/03-scientific-framework.md) | Evidence tiers, source disciplines, claims register, the cycle-and-cognition position |
| 4 | [`docs/04-mvp-blueprint.md`](docs/04-mvp-blueprint.md) | Scope, build plan, data map, privacy, safety, metrics |
| 5 | [`docs/05-traction-and-business.md`](docs/05-traction-and-business.md) | Growth loops, first 100 users, pricing, moats |
| — | [`prototype/index.html`](prototype/index.html) | The app. Open in any browser. No build step. |

---

## The three directions, resolved

You had three products, and they contradicted each other.

| Source | What it got right | What it got wrong |
|---|---|---|
| **maia** (your screens) | Warmth, the creature-as-mirror idea, visual life | A cast of per-phase creatures quietly encodes the biological determinism the product exists to reject |
| **Cadence** (V2 recording) | The strongest logic by far — evidence tiers, reason strings, honest re-planning, "your own pattern leads" | Cold; no reason for a stranger to care on day one |
| **METHOD** (V3 recording) | Tone and the best line in all three decks: *"Your biology is information. Not a limitation."* | Austere to the point of being generic; the name is not ownable |

**The resolution:** Cadence's logic, maia's warmth, METHOD's line.

Five decisions carry it:

1. **Narrow the user** from "ambitious women" to *women inside a dated, externally-verified preparation window* (CFA, thesis, half marathon, promotion cycle). This is the difference between a market and a user — and it is what makes the biology layer genuinely useful, because allocation under a deadline is the only context where phase information has real decision value.
2. **One creature, not three.** Continuous identity, parametric expression driven by four inputs, no voice, no needs, no streak. It resolves the open question in your one-pager and it keeps your own core principle literally true: *the creature is the mirror.* A mirror does not become a different mirror on day 19.
3. **Biology is one input among four, never a verdict.** Hard architectural rule: no recommendation may be generated where cycle phase is the only variable.
4. **The evidence tier is a visible UI primitive**, not a disclaimer. Three marks — your data (filled), research (hollow), hypothesis (dashed) — on every claim, everywhere.
5. **A null result is a valid product output.** *"No reliable cycle pattern in your data so far. That's a real finding."* No competitor can say this, because saying it undermines the marketing that drives their installs.

---

## Running the prototype

Open `prototype/index.html` in a browser. Single file, no dependencies, state persists in `localStorage`. A demo rail on the left suggests what to try; "Reset prototype to first run" clears it.

It is not a clickable mockup — the logic underneath is real:

- **The matcher is a live deterministic scoring function.** Change your check-in and the recommendation *and its reason* both change. Reason strings are assembled from the actual highest-contributing terms; if the engine cannot produce a true reason, it does not recommend.
- **Set Stress to 5** and a hard gate fires: regulation is offered before work, with the gate stated out loud.
- **Set Energy 5 / Focus 4** and it switches to the 50-minute block, because you have the capacity for depth today. **Set Energy 1** and it switches to a 5-minute tool.
- **Rate a session** and your rating enters `ToolEfficacy`, which is the highest-weighted term in the matcher. Your own results outrank the literature — that is principle 2 expressed as a number.
- **Patterns → Delete cycle data** and the product degrades gracefully instead of breaking, with the insights that relied on it withdrawn.
- **The creature** is a pure function of your logged state: energy drives size and openness, focus drives the clarity of the core, stress drives the irregularity of the edge, cycle phase tints the hue.

---

## What I could not do

- The two `C:\Users\micha\…` paths were not reachable from this cloud session. I worked from **one-pager v1**, not v2 — if v2 changed the thesis, the strategy doc may need a pass.
- **The name is not cleared.** Cadence Design Systems is a large public software company. I built under `Cadence` because it is your V2 and renaming your product uninvited is not my call, but get a trademark search before you spend anything on it. Lead alternative in doc 01 §4.4.
- **Citations are named, not sourced.** Doc 03 marks every claim needing a real citation with `[VERIFY]`. Your V2 prototype contains one specific study claim that must be sourced or removed before launch — the discipline has to start internally or the whole positioning is hollow.

---

## The one thing to do next

Doc 04 §3, Phase 0: **ten CFA candidates, a spreadsheet, and you matching tools by hand each morning for two weeks.** No code.

Everything in this architecture rests on one unproven assumption — that she will log three numbers a day. That is answerable in two weeks for free, and if the answer is no, every other decision here changes.

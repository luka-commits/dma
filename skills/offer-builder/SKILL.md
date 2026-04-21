---
name: offer-builder
description: |
  Formula-driven offer builder for DMA (Cold Email, DMs, FB-Posts, Sales Calls, Proposals). Based on Nick Saraev's offer framework: Conversion = (ROI × Trust) / Friction. Given a problem/niche/context, produces a quantified, time-bound, risk-reversed offer ready to paste into email/DM/page — plus 2 variants for A/B. Also has an Audit mode: paste an existing offer, get a formula-score + concrete fix. Use when the user says "build an offer for X", "what offer would work for [niche/product]", "audit this offer", "fix this cold email offer", or "/offer-build ...". Reads shared references that other skills (e.g. niche-research) also consume, so DMA-wide offer language stays consistent. Do NOT use for pricing strategy, guarantee construction deep-dive, or upsell-ladder design — those are out of scope.
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
---

# Offer Builder — DMA

One job: turn `problem + capability` into a Formula-compliant offer. Two modes: **Build** (create) or **Audit** (score existing).

## Input

- **Build mode**: `/offer-build "<problem or niche or context>"` — e.g. `/offer-build "HVAC companies not answering leads after hours"` or `/offer-build "recruitment firms AU — manual candidate screening"`
- **Audit mode**: `/offer-build audit "<paste existing offer text>"` or user pastes an offer and asks to score/fix it

## Core Formula (non-negotiable)

Read `references/formula.md` first. The short version:

```
Conversion Rate = (ROI × Trust) / Friction

Offer = [Quantified Outcome] + [Timeframe] + [Risk-Reversal] + [Low-Friction CTA]
```

An offer that misses any of the four components is incomplete. Flag the gap, don't paper over it.

## Build Mode — Pipeline

### Step 1 — Scope (≤30s)

Parse input for:
- **Problem** — what pain is this solving?
- **Niche/target** — who is this for?
- **Capability** — what can we actually deliver? (if unclear, read `~/Desktop/LifeOS/.claude/skills/niche-research/references/offer-fit.md` for DMA capabilities)
- **Channel** — cold email / DM / FB-post / sales-call / proposal (affects tone + friction-CTA)

If Problem or Capability is ambiguous, ask **one** clarifying question, then proceed. Don't ask 3.

### Step 2 — Build 3 Variants (≤2 min)

Read `references/examples.md` for worked patterns. Read `references/formula.md` for the 4 components.

Generate **3 variants** of the offer for A/B (per Luka's `feedback_slide_ab_testing` memory — always 2+ variants).

Each variant uses a different Formula-lever:

- **Variant A — Result-anchored**: Hard outcome metric + time + full money-back guarantee. (e.g. "I'll book you 20 meetings in 60 days or you don't pay.")
- **Variant B — Product-delivery-anchored**: Concrete asset/build + delivered fast + satisfaction-guarantee. (e.g. "I'll build you the same proposal template that made [Company] $5M, delivered in 48h, only pay if you love it.")
- **Variant C — Free-audit / foot-in-door**: Completely free value delivered upfront, no obligation, paid offer teased for after. (e.g. "Full SEO audit of your site, in your inbox within 24h, no charge.")

For each variant, show the 4 formula components explicitly in a breakdown block:

```
Variant A — Result-anchored
─────────────────────────────
Offer: "[full offer copy, 1–3 sentences]"

Outcome:      [specific, quantified deliverable]
Time:         [X days/weeks]
Risk-Reversal: [guarantee / no-pay-unless / satisfaction / money-back]
CTA-Friction: [one-click-meet / reply-with-yes / time-suggested / etc.]

Pocket-CEO Capability: [which capability this leans on]
Best Channel:          [cold email / DM / proposal / etc.]
When to use:           [ideal scenario — e.g. "high-trust niches with clear revenue pain"]
```

### Step 3 — Recommendation (≤30s)

End with ONE sentence: "Variant [X] is the one I'd ship first because [reason tied to channel + niche evidence]."

Not a menu of options. Pick one, justify it, let Luka redirect if he disagrees.

## Audit Mode — Pipeline

### Step 1 — Parse

Extract from the pasted text: stated outcome, stated time, stated guarantee, stated CTA.

### Step 2 — Score (out of 4)

| Component | Pass Criteria | Score |
|---|---|---|
| Outcome | Quantified + unambiguous | 1 or 0 |
| Time | Concrete timeframe (not "soon" / "fast") | 1 or 0 |
| Risk-Reversal | Explicit guarantee / money-back / no-pay-unless / satisfaction | 1 or 0 |
| CTA-Friction | One-click action, specific time, or default-to-yes path | 1 or 0 |

Read `references/roast-patterns.md` to flag the common fails Nick teardowns surface (vague-outcome, we-language, no-social-proof, link-in-email, etc.).

### Step 3 — Output

```
Current offer: [paste]

Score: [X]/4

Missing / Weak:
- [component]: [what's wrong, in one line]
- [component]: [what's wrong, in one line]

Patterns hit: [roast-pattern names, if any]

Rewritten offer:
[ship-ready copy, ≤3 sentences, Formula-compliant]

Why this works:
- Outcome: [how it's now quantified]
- Time: [how it's now bounded]
- Risk-Reversal: [guarantee used]
- CTA-Friction: [friction removed]
```

## Output Persistence

**Default**: Return result inline in the chat. Don't auto-write files.

**If user asks to save** ("save this to X" / "put this in the niche brief"): write to the path they name, or append to `~/Desktop/LifeOS/projects/dma/offer-portfolio.md` under a new section.

**Never** auto-create new files in the project tree without being asked — offers are drafts, not artifacts.

## Interop with `niche-research`

`niche-research` Phase 2 Synthesis reads `references/formula.md` (this skill's reference) as the single source of truth for offer structure. Both skills use the same formula. When updating the formula, only update `references/formula.md` — both skills pick it up.

If a `niche-research` run has produced a Recommended Offer that fails audit (score < 4), flag it in Section 5 of the niche brief rather than silently shipping.

## Out of Scope

- **Pricing strategy** (what to charge) — separate decision, grounded in track files
- **Guarantee construction deep-dive** (what can you realistically guarantee) — case-by-case with Luka
- **Upsell ladder / sequence design** — that's email-sequence territory, handled by `niche-research`
- **Brand voice / tone tuning** — this skill outputs formula-compliant structure; voice tweaks are a separate pass

## References

- `references/formula.md` — Saraev's Offer-Formula, 4 components, conversion-rate math
- `references/roast-patterns.md` — common offer fails from Saraev's 1.5h email roasts
- `references/examples.md` — 7 worked offers mapped to Pocket-CEO capabilities
- Source transcript: `~/Desktop/LifeOS/projects/dma/references/nick-saraev-cold-email-course-2026.md`

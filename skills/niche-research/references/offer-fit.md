# Pocket CEO — Offer-Fit Capability Matrix

Source: `~/Desktop/pocket-ceo/agency-lp/page-plan.md` (Master LP positioning).

**Use this file in Phase 0 (scoping) and Phase 2 (offer-hook synthesis).** Every offer we pitch to a niche must map to one capability below. **Never invent a capability we don't deliver.**

---

## Positioning Frame

> "Production AI for companies that need results."

Pocket CEO = AI agency for companies done experimenting. We ship production systems, not pilots.

**Audience:** Mid-market operators and enterprise decision-makers with a real problem, real budget, and impatience for slideware.

**Tone:** Confident, direct, outcome-first. Math-forward — every claim has a number. No marketing jargon.

---

## Two Tracks — Pick One Per Niche

Every niche gets classified into **one primary track** in Phase 0. Dual-track niches are rare — default to single-track unless evidence clearly supports both.

### TRACK 01 — Custom AI Solutions

**When to use:** niche has a *specific, high-value problem* that off-the-shelf tools don't solve. Typically: one broken workflow, one data-silo, one high-stakes voice interaction. Usually mid-market with existing stack, not greenfield.

**Capabilities (only these — don't invent):**

| Capability | What it actually does | Signal that niche fits |
|------------|-----------------------|------------------------|
| **Voice Agents** | Human-grade phone handling at scale. Inbound receptionist, outbound qualification, appointment booking. | Niche has high call-volume, missed-call problem, after-hours gap, or receptionist-cost pain |
| **Custom Automations** | Cross-system workflows that no single tool covers. E.g., intake form → Salesforce → Slack → calendar → invoice. | Niche uses 3+ disconnected tools, manual copy-paste, data re-entry complaints |
| **RAG & Knowledge Agents** | AI trained on client's own docs, data, SOPs. Internal search, customer-facing Q&A, document drafting. | Niche has large internal knowledge base, frequent repeat-questions, onboarding bottleneck, compliance-doc search |
| **Enterprise Integrations** | Connect systems that don't talk. Custom API middleware, webhook layers, sync engines. | Niche has legacy system + modern SaaS that don't sync, data-silo pain |

**Engagement:** Project-based (4-12 weeks), scoped after free Discovery call. Then ongoing evolve-phase if ROI proven.

---

### TRACK 02 — AI Operating Systems

**When to use:** niche wants *the whole stack* — lead capture, conversation, booking, follow-up, reporting — running 24/7 under one roof. Typically: operationally-heavy SMB/mid-market with leaky funnel, missed-lead problem, no existing ops infrastructure or bad one.

**Capabilities (only these — don't invent):**

| Capability | What it actually does | Signal that niche fits |
|------------|-----------------------|------------------------|
| **CRM + Messaging Automation** | Centralized, multi-channel (SMS, email, WhatsApp, webchat). All leads in one inbox, auto-routed. | Niche leaks leads across channels, no single source of truth, reps re-type same messages |
| **AI Conversation & Voice Agents** | Inbound + outbound. Qualify leads, book calls, re-engage cold leads, handle common Qs. | Niche has inbound volume exceeding human capacity, after-hours gap, slow response-time complaint |
| **Speed-to-Lead + Capture** | Sub-60s response to new leads. Form → SMS → call → booked appointment, automated. | Niche competes on response-time, loses leads to faster competitors, currently responds in hours/days |
| **Analytics + Reporting** | Real-time dashboards: lead source, conversion, rep performance, revenue attribution. | Niche flies blind on KPIs, can't attribute revenue, operator wants one-glance view |
| **Ongoing Optimization** | Monthly iteration — new workflows, A/B tests, playbook updates. Not set-and-forget. | Niche is competitive, funnel needs constant tuning, operator values partnership |

**Engagement:** Monthly retainer + setup fee, three tiers. Ongoing from month 2 onward. Cancel monthly.

**Existing Pocket CEO delivery stack for AIOS:** GoHighLevel, n8n, Make, Twilio/Retell voice, OpenAI/Anthropic, HubSpot/Salesforce connectors.

---

## Decision Logic — Phase 0 Scoping

Use this during `/niche-research <niche> <geo>` Phase 0:

1. **Is the pain concentrated in one workflow or one interaction?** → Custom AI Solutions
2. **Is the pain distributed across the whole ops stack (leads → close → retention)?** → AI Operating Systems
3. **Does the niche already have a working CRM + ops layer and just needs one missing piece?** → Custom
4. **Does the niche have no real ops layer, or is their current one fragmented?** → AI OS
5. **Tie-breaker:** What's the budget profile? Custom tolerates $15-60k project fees. AIOS starts ~$1k setup + $297-697/mo. Above $5k/mo retainer = stronger Custom-fit (higher margin per client).

If genuinely 50/50: default to **AIOS** — lower entry friction, recurring revenue, easier to expand into Custom later.

---

## Anti-Patterns — Do NOT Offer

These are capabilities we **don't** deliver. If a niche's top pain maps here, either:
- Flag as "outside Pocket CEO scope" in Phase 2 output
- Reframe to an adjacent capability we *do* have

| Anti-Capability | Why Not | What We Offer Instead |
|-----------------|---------|------------------------|
| Paid Ads Management | Not our stack. Partners handle it via white-label if needed, but it's not a lead offer. | Focus on conversion-side (lead → booked call) not acquisition-side |
| SEO / Content Marketing | Not our stack. | N/A — walk away if this is the core need |
| Full custom software builds (SaaS) | Out of scope — we build AI systems, not general software. | Offer integration layer around their existing tools instead |
| Pure "ChatGPT consulting" / AI training workshops | Not a system — pilots that die. | Pitch a shipped deployment, not a workshop |
| Data labeling / ML model training from scratch | Not our lane — use off-the-shelf foundation models + RAG. | RAG & Knowledge Agents instead |
| Voice-cloning for marketing content | Out of scope + reputational risk. | Voice Agents for operational calls only |

---

## Offer-Hook Template (For Phase 3 Email Generation)

Every email's value-prop must slot into this template:

```
For [niche] struggling with [specific pain point from Phase 1],
we build [Pocket-CEO capability from matrix above]
that [measurable outcome with number if possible].

[Proof point — case study industry, or stack-credibility, or process-credibility].

[Permission-based CTA: "open to a quick look?" or "worth a 15-min scope call?"].
```

Example for a niche where pain = "missed after-hours calls cost $30k/mo in lost bookings":
```
For [recruiting firms in AU] losing candidates to after-hours missed calls,
we build [Voice Agents] that pick up every inbound,
qualify, and book a human call-back inside 60 seconds.

We've shipped similar systems for professional-services firms with
$600k+ avg ROI and 87% response-time cuts.

Open to a 15-min walkthrough of what that looks like for [company]?
```

---

## Quick-Reference Sanity Check

Before writing offer-copy in Phase 3, verify:

- [ ] Offer maps to **exactly one** capability above (or one per track if dual-track was justified in Phase 0)
- [ ] Outcome claim has a **number** (percentage, hours saved, $, response-time)
- [ ] No anti-pattern capabilities snuck in
- [ ] Tone matches LP: math-forward, direct, no jargon ("leverage", "unlock", "transform" are banned)
- [ ] Active verbs: "we ship", "we build", "we deploy" — not "solutions are delivered"

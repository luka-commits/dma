# Email Template — Pocket CEO Cold Email Sequence

**Use for Phase 3 of the niche-research skill.** This generates the 5-email cadence that ships into Instantly.

## Positioning — READ FIRST

This is **NOT** the Closed Loop positioning. **NOT** the Student/UNSW positioning. These exist in `COPYWRITING_PROFILE.md` but are for a different audience (local SMBs, ~$1k+ customer value service businesses).

**Pocket CEO positioning** (from `agency-lp/page-plan.md`):
- Audience: **mid-market operators and enterprise decision-makers**
- Tone: confident, direct, outcome-first. Founder-led. **Math-forward — every claim has a number.** No marketing jargon.
- Frame: "We don't run pilots. We ship systems."
- Author voice: Luka, founder of Pocket CEO. Not a student. Not a consultant.

**Do NOT use these in Pocket CEO emails:**
- "Bit out of the blue, I'm Luka from UNSW..." (Student positioning)
- "Never lose another lead" (Closed Loop tagline)
- "AI Receptionist + Review System" (Student-bundle copy)
- Emojis, smileys, "cheers mate"
- Forbidden jargon: *leverage, unlock, transform, revolutionize, empower, synergy*
- Dashes as pauses (em/en) — ellipses or periods only
- Paragraph blocks > 3 lines on mobile

**DO use:**
- Named outcomes with numbers: "cut response time 87%", "$600K avg ROI"
- Active verbs: "we ship", "we build", "we deploy"
- Concrete nouns: "voice agents", "lead capture layer" — not "AI-powered conversational interfaces"
- Permission-based CTAs over hard asks
- Short sentences. If > 20 words, split.

---

## Cadence Structure (Hoani-style adapted for Pocket CEO)

5 emails over 14 days. Same thread for E2–E5. Each email gets **3 subject-line A/B variants** for testing.

| # | Day | Intent | Tone | Length |
|---|-----|--------|------|--------|
| E1 | 0 | Open the door — name the pain, name the fix | Direct, math-forward | 60-90 words |
| E2 | 2 | Bump — one sentence, permission-based | Terse | 15-30 words |
| E3 | 4 | Proof — named outcome, relevant case | Credibility | 50-80 words |
| E4 | 7 | Specificity — a concrete slice they could try | Tangible | 60-90 words |
| E5 | 14 | Break-up — graceful close-out | Clean | 20-40 words |

---

## Required Instantly Variables

Every generated email uses these. Don't add new variables without updating `cold-email-pipeline/directives/import_to_instantly.md` first.

| Variable | Example Value | Used In |
|----------|---------------|---------|
| `{{greeting}}` | "Hi Sarah" or "Sarah" | Email open |
| `{{firstName}}` | "Sarah" | Body reference |
| `{{companyName}}` | "Apex Recruiting" | Body context |
| `{{city}}` | "Sydney" | Optional geo-personalization |
| `{{website}}` | "apexrecruiting.com.au" | Optional — "took a quick look at {{website}}..." |
| `{{header}}` | 1-word subject prefix (e.g. "Apex" or "recruiting") | Subject lines ONLY |

**Rule:** subject line gets `{{header}}`, NOT `{{firstName}}` or `{{companyName}}`. Body gets the others.

---

## Email 1 (Day 0) — The Opener

**Structure: Context → Value → Permission** (3-sentence formula, but expanded to ~4-6 sentences here.)

**Subject variants (pick 3):**
- `{{header}} quick q`
- `{{header}} — [pain-word]` (e.g. "Apex — missed calls")
- `{{header}} thought for you`

**Body skeleton:**
```
Hi {{greeting}},

[Context — 1 sentence naming the niche-specific pain, grounded in Phase 1 evidence. Do not claim to have "noticed" anything you haven't actually scraped.]

[Value — 1-2 sentences naming the specific Pocket CEO capability + outcome with a number. Must come from offer-fit.md matrix.]

[Proof signal — 1 sentence: either a case-study industry reference or a production-credibility line.]

[Permission CTA — 1 sentence. Low pressure, binary-answer friendly.]

Luka
Pocket CEO
```

**Filled example (niche: recruiting firms AU, offer: Voice Agents for after-hours):**
```
Hi {{greeting}},

Most recruiting firms I talk to in {{city}} are losing 20-30% of candidate callbacks after 5pm — the next-day follow-up usually lands on a voicemail.

We ship voice agents that pick up every inbound call, qualify the candidate, and book a human call-back inside 60 seconds. Production systems, not chatbots.

Shipped similar for a mid-market recruitment firm last quarter — cut missed-call leakage 78%.

Worth a 15-min look at what that would run for {{companyName}}?

Luka
Pocket CEO
```

**Generation rules for E1:**
- Pain claim (line 2) must trace to a Lane A finding in Phase 1 output. Cite it in the output-file's "sources" section.
- Outcome claim (line 3) must be a real Pocket CEO delivered outcome OR clearly framed as a benchmark, not a fake case. Generic math ("cut X by Y%") must be defensible.
- Never fabricate case studies. If Pocket CEO has no shipped case in that niche yet, use: "Same system architecture shipped in [adjacent-niche] — [result]." Be honest about adjacency.

---

## Email 2 (Day +2) — The Bump

Reply to E1. Same thread. Subject blank or `Re: [E1 subject]`.

**Body (entire email):**
```
{{firstName}} — did this land? Worth a 15-min scope on my side.

Luka
```

Alternatives:
```
{{firstName}} — closing my loop on this one. Still curious?

Luka
```

```
{{firstName}} — bumping this in case it got buried.

Luka
```

**Rule:** No new info. No new pitch. Just presence.

---

## Email 3 (Day +4) — The Proof

Same thread. Subject blank.

**Structure: One case, one number, one ask.**

```
Hi {{firstName}},

Quick one. For context, here's the kind of thing we ship:

[One-sentence case: niche + problem + outcome-with-number.
E.g., "Professional-services firm in Melbourne, voice agent for
after-hours inbound — cut missed-call leakage from 38% to 8% in 6 weeks."]

If that's the shape of problem you're looking at, happy to walk the architecture on a call.

Luka
```

**Rule:** Must be a real case OR a clearly-framed architectural analogue. If Pocket CEO doesn't have a direct case, use: "Architecture we've deployed elsewhere: [system], [outcome]. Transferable because [one-sentence reason]."

---

## Email 4 (Day +7) — The Specificity

Same thread. Subject blank.

**Structure: A concrete slice they could run as a starting point.**

```
Hi {{firstName}},

If the full system is too much right now, the smallest useful slice
looks like this:

— [concrete component 1 — e.g., "after-hours voice agent, inbound only"]
— [concrete component 2 — e.g., "routing to your current CRM"]
— [concrete component 3 — e.g., "daily Slack summary of captured leads"]

Typical ship time: [X weeks]. Scoped fee or monthly depending on the shape.

Want me to send over a one-pager?

Luka
```

**Rule:** The slice must be a real Pocket CEO deliverable. Pull components from `offer-fit.md` matrix, never invent.

---

## Email 5 (Day +14) — The Break-up

Same thread. Subject blank or "closing this out".

```
Hi {{firstName}},

Going to close this loop on my side. If the timing's off, totally fair.

If it ever shifts — or you'd like a teardown of what an AI operating
system looks like for {{companyName}} specifically — my door's open.

Luka
Pocket CEO
```

**Rule:** Clean. No guilt. No "last chance!" urgency. Pocket CEO's positioning demands confidence, not scarcity tactics.

---

## Output Contract for Phase 3

When generating the `Cold Email Sequence` section of `niches/<slug>.md`, produce exactly this structure:

````markdown
## Cold Email Sequence

### Email 1 — Day 0

**Subject variants (A/B):**
1. `[variant 1]`
2. `[variant 2]`
3. `[variant 3]`

**Body:**
```
[full email body with Instantly variables]
```

**Evidence trace:**
- Pain claim source: [link/reference to Phase 1 Lane A finding]
- Capability used: [capability name from offer-fit.md]
- Proof basis: [real case / architectural-analogue / benchmark — label honestly]

### Email 2 — Day 2 (Bump)
[...same structure, shorter...]

### Email 3 — Day 4 (Proof)
[...]

### Email 4 — Day 7 (Specificity)
[...]

### Email 5 — Day 14 (Break-up)
[...]

### Instantly Setup Notes
- Sequence delay: 2 days between E1→E2, 2 days E2→E3, 3 days E3→E4, 7 days E4→E5
- Stop-on-reply: ON
- Sending window: business hours in `{{city}}` timezone
- Thread-mode: Reply-chain (E2–E5 same thread as E1)
````

---

## Sanity Check Before Shipping

- [ ] No UNSW/student positioning
- [ ] No "Closed Loop" branding
- [ ] No emojis
- [ ] No em/en dashes as pauses
- [ ] At least 1 number in E1 (outcome claim)
- [ ] Every outcome claim has an evidence source or honest-adjacency label
- [ ] All variables exist in Instantly schema (`{{greeting}}`, `{{firstName}}`, `{{companyName}}`, `{{city}}`, `{{website}}`, `{{header}}`)
- [ ] Subject lines under 50 chars
- [ ] E2 under 30 words
- [ ] E5 is clean break-up, no urgency manipulation
- [ ] Offer maps to a real capability in `offer-fit.md`

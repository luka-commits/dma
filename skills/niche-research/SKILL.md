---
name: niche-research
description: |
  Evidence-based niche research for DMA cold email outreach. Given a niche + geo (e.g. "recruiting firms australia", "marketing agencies dach", "legal services uk"), runs parallel web research across Reddit, review platforms, industry reports, and competitor AI-agency landing pages — then synthesizes: top pain points (with verbatim source quotes), workflow/tooling gaps, competitor offering landscape, 3 offer hooks mapped to DMA capabilities (digitale Mitarbeiter-Rollen), and a 5-email Hoani-cadence cold email sequence ready for Instantly. Use when the user says "research niche X", "pain points for [industry]", "build a cold email angle for [niche]", or "/niche-research [niche]". Outputs one markdown file per niche to `projects/dma/niches/<slug>.md`. Do NOT use this for market validation of new business ideas (that's ETR's market-research); this is explicitly sell DMA digitale-Mitarbeiter-to-this-niche research.
allowed-tools:
  - Bash(firecrawl *)
  - Bash(python3 *)
  - Bash(mkdir *)
  - Bash(bash *)
  - Bash(ls *)
  - Bash(cat *)
  - Bash(test *)
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - WebSearch
---

# Niche Research — DMA Cold Email

Evidence-based niche brief generator. Input = `<niche> <geo>`. Output = ready-to-paste Cold Email Sequence + Offer + Pain Points, grounded in real Reddit/review/competitor data.

## Input

`/niche-research <niche-name> <geo>` — e.g. `/niche-research recruiting firms australia`.

Geo values accepted: `australia` (au), `dach` (de/at/ch), `us`, `uk`, `global`. Defaults to `global` if omitted.

## Output

**One** markdown file: `~/Desktop/LifeOS/projects/dma/niches/<slug>.md` where `<slug>` = `<niche-kebab>-<geo-code>` (e.g. `recruiting-firms-au.md`).

Updates `niches.md` index with a one-line link.

## Rules (non-negotiable)

1. **Every claim has a source URL.** If a claim isn't in a Lane output file, cut it. Invented stats kill credibility.
2. **Verbatim quotes only.** Paraphrased "customer voice" is useless. Minimum 3 verbatim quotes from the research, each with source URL and tier tag.
3. **Insufficient-data format.** When research comes up empty: use the `[DATA GAP]` block, not fluffy hedging.
4. **Tier every quote.** Awareness / Behavior / Active-buying. Views ≠ demand, upvotes ≠ purchase intent.
5. **No dashes in cold email copy.** Em/en dashes are AI tells. Use commas, periods, or line breaks.
6. **Map offers to DMA capabilities (digitale Mitarbeiter-Rollen).** See `references/offer-fit.md`. Never invent a capability we don't deliver.

---

## Pipeline

### Phase 0 — Scoping (≤2 min, human-in-loop)

Read `references/offer-fit.md` for the DMA capability matrix.

Cross-check against `references/nick-saraev-framework.md` — Nick's 3 filters (digital-first / $1k+ deal-size / low-regulation) as directional sanity-check. If the niche fails a filter, flag it in the scope-confirmation note with specific reason (e.g., "healthcare clinics: fails Nick-Filter 3 / HIPAA — DMA can still ship, expect 30-50% implementation premium"). If niche is on Nick's recommendation list, note that as "directionally validated by external source."

Also consult `references/generalist-playbook.md` — covers the 6 niches that "always work" (High-Touch SaaS, Recruitment, Coaches, Marketing Agencies, Financial Services, B2B Tech) with pain-pattern fingerprints + baseline offering angles. Use as: (a) if the current niche matches one of the six, inherit the baseline pain pattern as Phase 1 priors so Lane A can go deeper instead of rediscovering basics; (b) if the niche is adjacent, note which generalist fingerprint it resembles and where it likely differs; (c) if the niche is off-map, flag it — novel niches need heavier Lane A lift.

Check if the niche file already exists:
```bash
test -f ~/Desktop/LifeOS/projects/dma/niches/<slug>.md && echo "EXISTS" || echo "NEW"
```

If EXISTS: ask user — "Brief for <slug> exists. Extend (deeper research on gaps) or Redo (full rerun)?" Wait for answer.

If NEW: present a 4-line scope confirmation:
```
Niche:        <niche-name>
Geo:          <geo>
Offer focus:  Custom AI Solutions | AI Operating Systems | Auto-decide based on findings
Evidence floor: 8 pain points, 3 verbatim quotes, 5 competitor offerings (or honest gap report)
```

Ask: "Confirm scope, or want to narrow the niche (e.g. 'recruiting firms' → 'tech-recruiting firms 20-100 employees AU')?"

Narrower niche = better pain points. If user picks broad, proceed but flag in final brief.

### Phase 0.5 — Preflight (≤30s)

Run `bash ~/Desktop/LifeOS/.claude/skills/niche-research/scripts/preflight.sh`. It prints a `TOOL_STATUS` block:

```
| Tool       | Status | Note                                  |
|------------|--------|---------------------------------------|
| Firecrawl  | OK     | 247 credits remaining                 |
| OpenRouter | OK     | Perplexity sonar reachable            |
| Apify      | OK     | Token present (optional)              |
| WebSearch  | OK     | Always available                      |
```

Hard-fail only on: Firecrawl credits < 20 OR OpenRouter unreachable. Apify missing = Lane A falls back to Perplexity deep (warn, don't fail).

Pass TOOL_STATUS into each Lane so degraded tools are skipped.

**Service-state check before key-rotation:** if any tool 404s on its root URL (e.g., `curl -s -o /dev/null -w "%{http_code}" https://api.firecrawl.dev/`), the service itself is degraded — don't burn time rotating keys. Mark degraded and move on.

### Phase 0.75 — Tool-Stack & Marketplace Pre-Scan (≤3 min, BLOCKING)

Runs **before** Phase 1 Lane A/C. Prevents wasting Pain-Point research on already-solved territory.

**Why this phase exists:** If a niche's dominant ATS/CRM already has 8 AI-screening apps in its marketplace (observed pattern: JobAdder has 8+ AI apps, Bullhorn has Amplify + 100+ partners), the "AI screening" Offer is dead on arrival. Learn the crowded categories first, then let Phase 1 Lane A hunt in the uncrowded ones.

**Queries (run in parallel in a single message):**

```bash
# 1) Tool-stack synthesis (what's dominant in this niche)
python3 ~/Desktop/escapedtherat-v2/scripts/perplexity-query.py --model pro \
  "What software tools do [NICHE] businesses in [GEO] typically use for day-to-day operations? List dominant ATS/CRM/ops tools. For each, cite source URL." \
  > /tmp/niche-research/<slug>/lane-b-tools.md

# 2) Marketplace + off-the-shelf AI scan (piggybacks on the guess from Perplexity of likely-dominant tools)
python3 ~/Desktop/escapedtherat-v2/scripts/perplexity-query.py --model pro \
  "For [NICHE] in [GEO]: which AI-automation apps are already integrated in the top 2-3 dominant ATS/CRM marketplaces? Also list off-the-shelf AI SaaS products sold directly to this niche. For each: what it automates, pricing tier, source URL." \
  > /tmp/niche-research/<slug>/marketplace-prescan.md
```

**Crowded-Category Filter Gate:**

Read both files. Extract:
- **Crowded categories** = any automation-type where ≥3 off-the-shelf SaaS or marketplace apps already exist
- **Likely-whitespace categories** = no existing app, or only 1 and it's thinly reviewed / narrow

Present to user (≤6 lines):
```
Tool-Stack + Marketplace scan complete:
  Dominant tools:     <T1>, <T2>, <T3>
  Crowded categories (AVOID as Offer): <cat1>, <cat2>, <cat3>
  Likely whitespace (Lane A hunts here): <cat1>, <cat2>
  Proceed Phase 1 with Lane A focused on uncrowded categories? (Y/n/override)
```

On `Y` → Phase 1 Lane A queries are **rewritten to probe only the likely-whitespace categories**, not generic "pain points". On override → use user's direction. On `n` → niche likely not viable, discuss with user.

**Phase 1 Lane C Layer 2/3 is now prefilled** from this pre-scan — Phase 1 verifies + deepens (scrapes pricing pages, marketplace app-counts), not discovers from scratch.

### Phase 1 — Parallel Research (8–12 min, 3 Lanes)

Create temp dir: `/tmp/niche-research/<slug>/`.

Run all three Lanes **in parallel** (one message, three Bash tool calls + any Perplexity/Firecrawl commands). Each Lane writes its own file, so no conflicts.

#### Lane A — Pain Points

**Goal**: 8–10 concrete daily pain points, each with verbatim quote + source URL + tier tag.

**Queries** (run in sequence within the Lane):

```bash
# 1) Perplexity deep for pain-point synthesis with citations
python3 ~/Desktop/escapedtherat-v2/scripts/perplexity-query.py --model deep \
  "What are the top 10 operational pain points that [NICHE] businesses in [GEO] complain about? Focus on repetitive work, manual processes, communication bottlenecks, and tool limitations. For each pain point include: (a) one verbatim quote from a forum/Reddit/review with exact source URL, (b) how frequently it's mentioned. Cite everything."

# 2) Firecrawl Reddit discovery (site:reddit.com gives real URLs, Perplexity fabricates)
firecrawl search "site:reddit.com [NICHE] frustrating OR tedious OR nightmare" --limit 10
firecrawl search "site:reddit.com r/[INDUSTRY_SUBREDDIT] daily problems" --limit 10

# 3) Scrape top 3 Reddit threads surfaced above
firecrawl scrape "<reddit-thread-url>" --only-main-content
# ... repeat for 2 more threads

# 4) If Apify OK: targeted Reddit thread scrape for specific problem threads
python3 ~/Desktop/escapedtherat-v2/scripts/social-scrape.py reddit "<high-value-thread-url>"
```

**Output** → `/tmp/niche-research/<slug>/lane-a-pain-points.md` — structured as:

```markdown
# Lane A — Pain Points

## Source Inventory
- Reddit threads scraped: [list URLs]
- Perplexity queries run: [list]
- Forums/reviews checked: [list]

## Pain Points (raw, before ranking)

### PP1 — <short label>
**Quote:** "<verbatim quote>"
**Source:** <URL>
**Source-Type:** `PRACTITIONER-VOICE` (Reddit/forum/review by someone IN the niche) | `INDUSTRY-BLOG` (agency/consultancy blog ABOUT the niche) | `INFERRED` (my extrapolation, no direct quote)
**Tier:** Awareness | Behavior | Active-buying
**Frequency signal:** [N mentions across sources | single mention | etc]

[... PP2, PP3, ...]

## Source-Type Summary
- Practitioner-voice quotes found: `<N>` (from `<sources>`)
- Industry-blog quotes found: `<N>`
- Inferred / extrapolated pain points: `<N>`

## [DATA GAP]
- What we searched: ...
- What we found: nothing / thin / only tangential
- Why the gap likely exists: ...
```

**Source-Type Rule**: `PRACTITIONER-VOICE` is the only type that can earn `HIGH CONFIDENCE` in Phase 2. `INDUSTRY-BLOG` ceilings at `MEDIUM CONFIDENCE`. `INFERRED` ceilings at `HYPOTHESIS` (never CONFIDENCE). Firecrawl-degraded runs almost always produce zero practitioner-voice → the brief **must** label the synthesis floor honestly.

#### Lane B — Workflow + Tooling Gaps

**Goal**: Top 5–7 tools this niche uses today + 3–5 documented gaps (from reviews).

**Queries**:

```bash
# 1) Perplexity pro for tool-stack synthesis
python3 ~/Desktop/escapedtherat-v2/scripts/perplexity-query.py --model pro \
  "What software tools do [NICHE] businesses in [GEO] typically use for day-to-day operations? List: CRM, communication, scheduling, billing, reporting. Include market-leading tool per category and 2026 pricing. Cite sources."

# 2) G2/Capterra review scrape for top tools (pick top 2–3 from Perplexity output)
firecrawl search "<tool-name> review site:g2.com OR site:capterra.com" --limit 5
firecrawl scrape "<top-review-page-url>" --only-main-content

# 3) Industry report (if Perplexity surfaces one)
firecrawl search "[NICHE] industry report 2025 2026 automation digital transformation" --limit 5 --categories pdf,research
firecrawl scrape "<report-url>" --only-main-content
```

**Output** → `/tmp/niche-research/<slug>/lane-b-workflows.md`:

```markdown
# Lane B — Workflows + Tooling Gaps

## Typical Tool Stack
| Category | Tool(s) | Pricing | Source |
|----------|---------|---------|--------|
| CRM      | ...     | ...     | <URL>  |
| ...      | ...     | ...     | ...    |

## Documented Gaps (from reviews)
### Gap 1 — <label>
**Complaint:** "<verbatim review quote>"
**Source:** <URL> (Platform: G2/Capterra/Trustpilot)
**What this means:** <1-sentence interpretation>

## Industry Context
- <finding from report, with source>
```

#### Lane C — Competitor Landscape (AI Agencies + SaaS + Marketplace)

**Goal**: 3-part competitor map. **Do not just search "AI automation agency X"** — that gives a shallow whitespace claim. Whitespace must be true across all three layers:

1. **AI Agencies** (5 direct competitors) — same delivery model as DMA
2. **SaaS Products** (3-5 off-the-shelf tools) — "why don't they just buy X?" check
3. **ATS/Platform Marketplaces** (2-3 add-on apps) — native integrations that may already solve the pain

A whitespace that's clean against AI-agencies but crowded with SaaS = **not whitespace**. Pitch must address "what makes our custom build better than $X/mo SaaS" or the angle dies on first prospect objection.

**Queries**:

```bash
# Layer 1: AI Agencies
firecrawl search "AI automation agency for [NICHE] [GEO]" --limit 10
firecrawl search "[NICHE] AI consultant OR implementation partner" --limit 10
firecrawl scrape "<agency-url>" -Q "What is their offer for [NICHE]? Pricing? Main hook?"
firecrawl search "facebook.com/ads/library <agency-name>" --limit 3

# Layer 2: SaaS Products — off-the-shelf alternatives
firecrawl search "[NICHE] AI software 2026 OR best [NICHE] automation tool" --limit 10
firecrawl search "site:g2.com [NICHE] AI" --limit 5
firecrawl search "site:producthunt.com [NICHE]" --limit 5
# For each top SaaS: check pricing page + what they automate
firecrawl scrape "<saas-pricing-page>" --only-main-content

# Layer 3: Platform Marketplaces (the dominant tools in Lane B get checked for their app-stores)
# e.g. if Lane B finds JobAdder + Bullhorn as dominant, query their marketplaces:
firecrawl search "[DOMINANT_TOOL_1] marketplace OR app store integrations AI" --limit 5
firecrawl search "[DOMINANT_TOOL_2] integrations directory AI screening OR automation" --limit 5
```

**Prefill from Phase 0.75**: Layer 2 (SaaS) and Layer 3 (Marketplace) candidate lists are already surfaced in `marketplace-prescan.md`. Phase 1 Lane C deepens: scrape pricing pages, verify marketplace app-counts, capture verbatim headlines/CTAs. Don't re-discover — verify.

**Output** → `/tmp/niche-research/<slug>/lane-c-competitors.md`:

```markdown
# Lane C — Competitor Landscape

## Layer 1: AI Agencies (Top 5)
### C1 — <Agency Name>
- **URL:** <url>
- **Offer:** <what they sell>
- **Pricing:** <price or "not public">
- **Headline:** "<verbatim>"
- **CTA:** "<verbatim>"
- **Running ads?:** Yes/No

## Layer 2: SaaS Products (Top 3-5)
### S1 — <Product Name>
- **URL:** <url>
- **What it does:** <verbatim or paraphrased with attribution>
- **Pricing:** <$/user/mo>
- **What it does NOT do:** <gap that opens room for custom build>
- **Source:** <URL>

## Layer 3: ATS/Platform Marketplace Apps
### M1 — <App Name in [DOMINANT_TOOL] marketplace>
- **Integrates with:** <JobAdder | Bullhorn | HubSpot | etc>
- **Function:** <what the add-on does>
- **Pricing:** <$ or "bundled">
- **Source:** <marketplace URL>

## Crowded Angles (claims multiple competitors make across ALL 3 layers)
- "<angle>" — N competitors (mix of A, S, M)
- ...

## True Whitespace (no Agency + no SaaS + no Marketplace-App does this)
- <angle 1> — verified across all 3 layers
- <angle 2>

## Soft Whitespace (clean against Agencies, but SaaS/Marketplace covers it)
- <angle> — covered by: <which SaaS / marketplace app>
- **Implication:** pitch must address "why not just use <X>?" or drop this angle
```

### Phase 1.5 — Evidence-Floor Gate (≤30s, BLOCKING)

Before synthesis runs, **count actual practitioner quotes in Lane A output**:

```bash
SLUG=<slug>
PRAC_COUNT=$(grep -c "^\*\*Source-Type:\*\* PRACTITIONER-VOICE" /tmp/niche-research/$SLUG/lane-a-pain-points.md 2>/dev/null || echo 0)
TOTAL_QUOTES=$(grep -c "^\*\*Quote:\*\*" /tmp/niche-research/$SLUG/lane-a-pain-points.md 2>/dev/null || echo 0)
echo "Practitioner-voice: $PRAC_COUNT | Total quotes: $TOTAL_QUOTES"
```

**Gate decision table:**

| Practitioner-Voice Count | Action |
|--------------------------|--------|
| ≥3 | Proceed to Phase 2 as FULL mode |
| 1–2 | Proceed, but Overall Confidence ceilings at `MEDIUM`; flag in Section 9 |
| 0 | **STOP. User decision required — no silent ship.** |

If 0 practitioner-voice → present the user with three explicit options (do NOT default to B):

```
Lane A ended with 0 practitioner-voice quotes (only industry-blog / inferred).
Reasons this happens:
  (a) Niche doesn't complain online → cold-email won't convert either
  (b) Tool-degradation (Firecrawl down) blocked Reddit/forum scrape
  (c) Query mismatch — narrower niche or geo-specific channels needed

Options:
  [A] Abort — niche likely not cold-email-fit
  [B] Proceed to HYPOTHESIS-only brief. Ship + let reply-rate validate the Pain assumption in-market.
  [C] Broaden Lane A sources (industry podcasts, LinkedIn posts, YouTube comments, geo-specific forums) and retry.

Which?
```

Wait for user reply. The whole point of this gate is to prevent auto-shipping thin briefs on AI assumptions.

### Phase 2 — Synthesis (≤3 min)

Read all three Lane files. Cross-reference. Apply `references/offer-fit.md` capability matrix.

Also re-check `references/generalist-playbook.md`: if the niche matched a generalist fingerprint in Phase 0, confirm Lane A pain points align with the baseline pattern. Corroboration = `HIGH CONFIDENCE`. Divergence = a regional/segment-specific finding worth calling out (note it in the Whitespace section).

**Evidence discipline**:
- Any claim going into the final brief must appear in at least one Lane file. Grep to verify if unsure.
- Confidence is gated by **Source-Type**, not Lane-count:
  - `HIGH CONFIDENCE` = Practitioner-voice quote (Reddit, forum, review by actual niche-practitioner) **AND** corroborated by ≥1 other Lane/source
  - `MEDIUM CONFIDENCE` = Industry-blog / analyst / consultancy source, or Practitioner-voice uncorroborated
  - `HYPOTHESIS` = Inferred / extrapolated / Nick-Saraev-playbook transfer with no direct niche-quote. **Never** label as CONFIDENCE.
- Contradictions between Lanes → flag both sides.
- **Practitioner-voice floor**: If a niche-brief has **zero practitioner-voice quotes** (e.g. DEGRADED mode with Firecrawl-out), ALL pain points drop to `HYPOTHESIS` ceiling regardless of market-stats. The brief then adds a `Practitioner-Voice Gap` warning in Section 9 and recommends: "Re-run when Firecrawl/Reddit-scrape restored, OR validate via cold-email reply-rate as market-test."

**Synthesize**:

1. **Top 5 pain points** (ranked by: urgency signal × fit-with-Pocket-CEO-capabilities × frequency)
2. **3 offer hooks** mapped to DMA capabilities — use `references/offer-fit.md` to match pain point → capability. Each hook = 1 Pain Point → 1 Specific Automation → 1 Outcome Metric.
3. **1 Recommended offer** (pick strongest hook) with a concrete demo idea Luka could build in 1 day. **Offer structure is non-negotiable** — read `~/Desktop/LifeOS/.claude/skills/offer-builder/references/formula.md` and write the recommended offer with all 4 components (quantified outcome + timeframe + risk-reversal + low-friction CTA). If any component is missing or unquantifiable from evidence, mark the offer `DRAFT — missing [component]` rather than shipping a partial offer.
4. **Competitor whitespace call-out** — which offer hook is NOT in the crowded-angles list

### Phase 2.5 — Partial Brief + Approval Gate (HITL, BLOCKING)

**Non-negotiable**: do NOT generate the email sequence on AI assumptions. Luka signs off on Pain + Offer first.

Write the brief file `~/Desktop/LifeOS/projects/dma/niches/<slug>.md` with **Sections 1–5, 7, 8, 9** filled in (Summary, Pain Points, Tooling Gaps, Competitors + Whitespace, Offer Options, Lead Filter Hints, Sources, Data Gaps).

**Section 6** (Cold Email Sequence) is written as a placeholder:
```markdown
## 6. Cold Email Sequence — **PENDING APPROVAL**

> **Nicht generiert.** Email-Copy wird erst nach Luka's expliziter Sign-off auf (a) Pain-Points (Section 2) und (b) Recommended Offer (Section 5) geschrieben. HITL-Gate per Skill-Regel.
```

**Section 10** (Next Steps) becomes the explicit approval prompt:
```markdown
## 10. Next Steps — Approval Gate

**Gate 1 — Pain Points (Section 2):**
- Top 5 Pain Points in Ranking + Fit ok?
- Was raus, rein, rauf/runter?
- Tier-Einordnung ok?

**Gate 2 — Offer Options (Section 5):**
- Recommended Option ok oder B/C?
- Kombi möglich?
- Pricing-Anchor realistisch für Ziel-Geo/Segment?
- 1-Day-Demo-Idee ok als Proof-Vehikel?
```

Then **STOP**. Print a compact summary to the user (≤10 lines):

```
Niche brief (partial) ready: <niche> (<geo>)
  File:              projects/dma/niches/<slug>.md
  Mode:              FULL | DEGRADED: <what>
  Pain Points:       <N> ranked — Top: <PP1 label> (<tier>)
  Source mix:        <N> practitioner-voice | <N> industry-blog | <N> inferred
  Overall Confidence:  HIGH | MEDIUM | HYPOTHESIS
  Offer Options:     A (rec): <hook>  |  B: <hook>  |  C: <hook>
  True Whitespace:   <angle verified across Agencies + SaaS + Marketplace>
  Soft Whitespace:   <angle where SaaS/Marketplace already plays>
  Sources:           <N>

PAUSED — Review Section 2 (Pain) + Section 5 (Offer) and reply:
  - Pain: keep / adjust (which) / drop (which) / reclassify confidence
  - Offer: A / B / C / combine / change pricing / address Soft-Whitespace objection
Once confirmed I'll write the 5-email sequence (Phase 3).
```

**Do NOT proceed to Phase 3 until the user replies with explicit approval.** "Looks good, continue" or equivalent sign-off on BOTH gates = proceed. Partial approval (only Pain, not Offer, or vice versa) = ask the missing gate, don't assume.

If the user asks for Pain-Point or Offer edits: update Section 2/5 directly via Edit, re-present the gate, wait again. Iterate until sign-off.

### Phase 3 — Cold Email Sequence (≤3 min, POST-APPROVAL ONLY)

**Precondition**: Both Gate 1 (Pain) and Gate 2 (Offer) signed off in Phase 2.5. If not, go back.

Load `references/email-template.md`. Generate a 5-email Hoani-cadence sequence (Day 0 → 2 → 4 → 7 → 14) that:

- Uses DMA positioning (not Closed Loop, not Student/UNSW — see `offer-fit.md`)
- Injects the Top 1 Pain Point and Recommended Offer from Phase 2
- Uses Instantly variables **exactly** as in the pipeline: `{{greeting}}`, `{{firstName}}`, `{{companyName}}`, `{{city}}`, `{{website}}`, `{{header}}`
- Follows 3-Sentence-Formula (Context → Value → Permission) for Email 1
- Escalates CTAs: Email 1 permission → Email 3 specific times → Email 5 respectful breakup
- **NO dashes** (em/en/hyphens-as-pauses). Only periods, commas, line breaks.
- **NO links in Email 1** (deliverability rule)
- Provides 3 subject-line A/B variants per email (except follow-ups that keep the thread)

### Phase 4 — Patch Email Section Into Existing File (≤2 min, POST-APPROVAL ONLY)

File already exists from Phase 2.5. **Do not rewrite the whole file.** Use `Edit` to replace Section 6 (Cold Email Sequence — PENDING APPROVAL placeholder) with the generated sequence, and update Section 10 (remove approval-gate block, replace with post-approval next-steps: build demo, scrape leads, import Instantly, measure).

Also update Section 1 (Summary) if the approval-pass revealed that Recommended Offer shifted (e.g., Luka chose Option B or a combination). Never drift pain/offer content silently — log it in Section 9 (Data Gaps + Confidence Notes): "Offer adjusted during approval: <what changed, why>".

### Phase 4 Reference — Full File Structure

(For Phase 2.5's initial write. The file has this exact structure.)

```markdown
# <Niche Display Name> (<GEO>)

**Slug:** <slug>
**Date:** <YYYY-MM-DD>
**Offer Focus:** Custom AI Solutions | AI Operating Systems
**Overall Confidence:** HIGH | MEDIUM | HYPOTHESIS (ceilinged by lowest-source-type in Pain Points)
**Practitioner-Voice Evidence:** `<N>` verbatim quotes from niche-practitioners | `0 (Practitioner-Voice Gap — validate via reply-rate)`
**Research Mode:** FULL | DEGRADED: Firecrawl | DEGRADED: OpenRouter

---

## 1. Summary

**Recommended Offer:** <one-sentence offer statement, DMA voice>
**Top Pain Point:** <one-sentence + tier tag>
**Key Competitor Whitespace:** <one-sentence>

---

## 2. Pain Points (Top 5, ranked)

### PP1 — <label> [HIGH CONFIDENCE | Behavior tier | Source-Type: PRACTITIONER-VOICE]
**Pain:** <what it is>
**Verbatim:** "<quote>"
**Source:** <URL> (Reddit r/X, YYYY-MM-DD)
**Source-Type:** PRACTITIONER-VOICE | INDUSTRY-BLOG | INFERRED
**Fit:** Maps to DMA capability: <capability name>

[... PP2 ... PP5]

---

## 3. Workflow + Tooling Gaps

[Typical tool stack table + documented gaps — lift from Lane B]

---

## 4. Competitor Offerings + Whitespace

[5 competitors table + crowded angles + whitespace — lift from Lane C]

---

## 5. Offer Options

### Option A (Recommended) — <hook name>
- **Pain addressed:** PP1 + PP3
- **Capability (DMA):** <Custom AI / AI OS capability>
- **Outcome metric:** <measurable, math-forward>
- **Demo idea (1-day buildable):** <concrete>

### Option B — <hook name>
[... same structure]

### Option C — <hook name>
[... same structure]

---

## 6. Cold Email Sequence (Instantly-ready)

### Email 1 (Day 0) — Permission Ask

**Subject variants:**
- A: `{{header}} quick thought`
- B: `<variant 2>`
- C: `<variant 3>`

**Body:**
```
Hey {{firstName}},

<Sentence 1: Context, references niche + company>

<Sentence 2: Value prop, outcome-focused, concrete>

Mind if I show you how it works?

Cheers
Luka
```

### Email 2 (Day 2) — Deliver Value
[same thread — blank subject or "Re:"]
[body]

### Email 3 (Day 4) — NEW Thread, Specific Times
[subject variants]
[body]

### Email 4 (Day 7) — Different Angle
[same thread as Email 3]
[body]

### Email 5 (Day 14) — Breakup
[same thread]
[body]

---

## 7. Lead Filter Hints (manual scraper input)

Rough filter criteria for Apollo / Outscraper / FB-Ads-Scraper (convert manually):

- **Industry keyword(s):** <...>
- **Company size range:** <N–M employees>
- **Geo targeting:** <countries / cities>
- **Technographic signals:** using <tool X>, hiring <role Y>
- **Exclusion:** <what to filter out>

Not a ready Apollo URL — just the criteria. Build the query yourself with existing scrapers.

---

## 8. Sources (consolidated)

1. <URL> — Reddit r/X — accessed YYYY-MM-DD
2. <URL> — G2 review for Tool Y — accessed YYYY-MM-DD
3. ...

---

## 9. Data Gaps + Confidence Notes

- <what we couldn't verify>
- <where evidence was thin>
- <what a test campaign should watch for>
```

Then update `~/Desktop/LifeOS/projects/dma/niches.md` — add a line under `## Index` (create section if missing):

```markdown
- [<Niche Display> (<GEO>)](niches/<slug>.md) — <one-line recommended offer> (<YYYY-MM-DD>)
```

### Phase 5 — Present to User (POST-EMAIL)

Short summary (≤8 lines):

```
Niche brief COMPLETE: <niche> (<geo>)
  Approved Offer:  <recommended / adjusted offer>
  Top pain:        <PP1 label> (<tier>)
  Whitespace:      <angle>
  Emails:          5-email Hoani-sequence (Day 0/2/4/7/14) appended
  Sources:         <N> (<M verbatim)

File:  projects/dma/niches/<slug>.md
Next:  review sequence, build 1-day demo, scrape leads, import Instantly.
```

Done.

---

## Fallback Behaviour

- **Firecrawl credits low (<20) OR Firecrawl API dead** → print warning, replace Firecrawl-calls with WebSearch + WebFetch across all Lanes. Mark `[DEGRADED: Firecrawl]` in output. **Additionally**: expect zero practitioner-voice quotes from Reddit/forums (WebSearch doesn't reach into Reddit thread bodies reliably). Brief's Overall Confidence ceilings at `HYPOTHESIS` and Section 9 includes explicit `Practitioner-Voice Gap` warning. Do not paper over this by boosting industry-blog quotes into HIGH CONFIDENCE.
- **OpenRouter down** → abort Phase 1 with clear message ("Perplexity unreachable — fix `OPENROUTER_API_KEY` and retry"). Research quality floors without it.
- **Apify missing token** → Lane A skips `social-scrape.py`, uses Perplexity deep + Firecrawl scrape only. Warn, don't fail.
- **Zero Reddit results** for the niche → say so in Lane A output. A niche that doesn't complain online is a niche that probably doesn't convert via cold email either. Flag prominently.
- **Too few competitors found** (<3 in Lane C) → two possibilities: (a) untapped opportunity, (b) niche doesn't work for AI automation. Present both interpretations, let user decide.

---

## Anti-Patterns (do NOT)

- Don't copy Closed Loop or Student/UNSW positioning from `COPYWRITING_PROFILE.md`. Those are different brands. This skill produces **DMA** copy.
- Don't add "industry stats" without a source URL. "Most X lose 60% of Y" without citation = invented.
- Don't let Perplexity URLs stand alone — Perplexity fabricates URLs. Verify via Firecrawl scrape or drop the claim.
- Don't skip Phase 0 scope confirmation. Wrong niche definition = wasted research.
- Don't include Lead-Filter as a working Apollo URL — the scope is hints only, manual query assembly.

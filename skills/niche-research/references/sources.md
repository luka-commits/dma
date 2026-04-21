# Sources Catalog — Niche Research

**Purpose:** Tool + source reference for Phase 1 parallel research. Each lane uses a subset. Don't invoke tools not listed here without documenting why.

**Credit budget per full run:** ~40-70 Firecrawl credits, ~$0.10-0.30 Perplexity (depending on deep usage), 0-1 Apify call.

---

## Tool Access — Quick Reference

### Perplexity via OpenRouter wrapper

Wrapper script: `~/Desktop/escapedtherat-v2/scripts/perplexity-query.py`

Env var needed: `OPENROUTER_API_KEY` in `~/Desktop/escapedtherat-v2/.env.local` (already set).

```bash
# Quick answer — sonar, fast, ~$0.001/call
python3 ~/Desktop/escapedtherat-v2/scripts/perplexity-query.py "query"

# Pro search — sonar-pro, deeper citations, ~$0.01/call
python3 ~/Desktop/escapedtherat-v2/scripts/perplexity-query.py --model pro "query"

# Deep research — sonar-deep-research, autonomous multi-step, ~$0.05/call
python3 ~/Desktop/escapedtherat-v2/scripts/perplexity-query.py --model deep "query"
```

**Model choice by lane:**
- Lane A (Pain Points): 1× `--model deep` (pain-synthesis) + 1× `--model pro` (verbatim-quote hunt)
- Lane B (Workflow/Tools): 1× `--model pro` (tool-stack profile) + optional 1× `sonar` (fact-check specific tool)
- Lane C (Competitors): 1× `--model pro` (competitor-landscape sweep)

**If OpenRouter quota is exhausted:** fall back to MCP `perplexity_ask` / `perplexity_research` (main conversation) or `WebSearch` (tag all results LOW confidence).

---

### Firecrawl

Env var needed: `FIRECRAWL_API_KEY` in `~/Desktop/escapedtherat-v2/.env.local` (already set).

Global CLI — available in any directory as `firecrawl ...`.

```bash
# Search — returns REAL URLs (Perplexity fabricates URLs; use Firecrawl for discovery)
firecrawl search "query" --limit 15                        # general
firecrawl search "query" --location "Sydney" --country AU   # geo-targeted
firecrawl search "query" --categories research,pdf          # reports/whitepapers
firecrawl search "site:reddit.com [niche] [pain-term]" --limit 10

# Scrape — extract clean content from a URL
firecrawl scrape "[url]" --only-main-content
firecrawl scrape "[url]" -Q "What pain points do customers mention?"   # AI-extract, 5 credits
firecrawl scrape "[url]" --country AU                                   # geo-rendered

# Map — discover URLs on a site (used for competitor landing-page walk)
firecrawl map "[url]"
firecrawl map "[url]" --search "pricing"

# Status — check credits before running
firecrawl --status
```

**Credit costs:** search = 1/query, scrape = 1/page (5 with `-Q`), map = 1/site.

**Preflight rule:** Abort Phase 1 if credits < 30. Ask Luka or skip the cheapest lane.

---

### Apify (social-scrape.py)

Wrapper: `~/Desktop/escapedtherat-v2/scripts/social-scrape.py`. Env: `APIFY_API_TOKEN` in `.env.local`.

**Use sparingly — credits are expensive.** Only call when a specific Reddit thread is known to be high-signal and Perplexity couldn't surface verbatim quotes.

```bash
# Reddit — specific thread URL only, NOT broad search
python3 ~/Desktop/escapedtherat-v2/scripts/social-scrape.py reddit "https://reddit.com/r/[sub]/comments/xyz/..."

# Google Maps — only if niche is a local service biz + we need structured review distribution
python3 ~/Desktop/escapedtherat-v2/scripts/social-scrape.py google-maps --search "[niche] [geo]" --limit 200 --sort recent
```

**Skip-rule:** If `APIFY_API_TOKEN` missing or errors, skip entirely. Perplexity deep covers 80% of Reddit sentiment.

---

### WebSearch (built-in tool)

Fallback when Perplexity + Firecrawl are both exhausted or for mainstream queries (news articles, Wikipedia-level facts). **Tag all WebSearch-only findings as LOW confidence** in output.

---

## Lane A — Pain Points (evidence-first)

**Goal:** 8-10 pain points with verbatim quotes + source URLs, tagged by evidence tier.

### Evidence Tiers (ETR-style — enforce in output)

| Tier | What it means | How to detect |
|------|---------------|---------------|
| **Active-buying** | Someone is actively searching for a solution, comparing tools, asking for recs. | Reddit "what tool do you use for X", G2 reviews mentioning pain + alternative, quote-request forum posts |
| **Behavior** | Someone describes a workaround, manual process, or recurring friction but isn't actively shopping. | "We just do it manually every Monday", complaints without next step, workflow-war-story posts |
| **Awareness** | Someone mentions the issue exists but no personal urgency. | Industry-report summaries, "trends" articles, thought-leadership think-pieces |

**Prefer Active-buying > Behavior > Awareness.** A single Active-buying quote beats 5 Awareness-tier summaries.

### Source Mix (Lane A)

| Source | Command | Tier usually surfaced |
|--------|---------|----------------------|
| Perplexity deep | `perplexity-query.py --model deep "What are the top 10 operational pain points for [niche] in [geo]? Include verbatim quotes from forum posts and review sites. Cite each."` | Behavior + some Active-buying |
| Reddit via Firecrawl search | `firecrawl search "site:reddit.com [niche] frustrated OR annoying OR broken OR workaround" --limit 10` | Active-buying + Behavior |
| Reddit thread scrape | `firecrawl scrape "[reddit-url]" --only-main-content` | Active-buying (comments) |
| Niche forums | `firecrawl search "site:[niche-forum].com pain OR frustrated" --limit 5` | Behavior |
| Twitter/X rants | `firecrawl search "site:twitter.com [niche] problem" --limit 10` | Behavior (noisy — verify) |
| Glassdoor/Indeed employee reviews | `firecrawl search "site:glassdoor.com [niche-company-type] review" --limit 5` | Behavior (internal ops pain) |

**Niche-forum starter list (expand as needed):**
- Recruiting: `recruitertoolbox.com`, `r/recruiting`, `r/humanresources`, LinkedIn posts
- Marketing agencies: `r/agency`, `r/marketing`, `r/PPC`, `agencyanalytics.com/blog` comments
- Healthcare/Clinics: `r/medicine`, `r/Residency` (US), `physicianonfire.com`
- Trades (electrical, HVAC, plumbing): `r/electricians`, `r/HVAC`, `ContractorTalk.com`
- Real estate: `r/realtors`, `biggerpockets.com` forums
- Logistics: `r/FulfillmentByAmazon`, `r/shipping`, `freightwaves.com`
- Legal/Law firms: `r/LawFirm`, `abovethelaw.com` comments

**Evidence-discipline rules:**
- Every quote gets its source URL.
- Paraphrases without URL = **cut** in synthesis.
- If Phase 1 can't find verbatim quotes for a top pain → tag `[DATA GAP — only awareness-tier evidence]` in Phase 2 output. Don't invent.

---

## Lane B — Workflow + Tooling Gaps

**Goal:** 5-7 typical tools in the niche's stack + 3-5 documented gaps (unmet needs, integration failures, feature complaints).

### Source Mix (Lane B)

| Source | Command | What to extract |
|--------|---------|-----------------|
| Perplexity pro | `perplexity-query.py --model pro "What software stack do [niche] in [geo] typically use? Include CRMs, scheduling tools, industry-specific software. Cite G2/Capterra where possible."` | Typical stack |
| G2 reviews via Firecrawl search | `firecrawl search "site:g2.com [tool-name] review" --limit 5` | Complaints, missing features |
| G2 review page scrape | `firecrawl scrape "[g2-review-url]" -Q "What do users say is missing or frustrating about this tool?"` | Verbatim gap-quotes |
| Capterra | Same pattern as G2 | Same |
| Industry reports | `firecrawl search "[niche] software report 2025" --categories research,pdf --limit 5` | Market-level tool-adoption stats |
| "Alternatives" pages | `firecrawl search "[tool-name] alternatives"` | Dissatisfaction signals |

**Gap-signal keywords to grep in scraped reviews:** "wish it had", "doesn't integrate", "missing", "have to export", "clunky", "workaround", "switched from".

**Output structure for Phase 2 synthesis:**
```
Typical Stack:
- [Tool A] — used for [function], [adoption signal]
- [Tool B] — ...

Documented Gaps:
- [Gap 1] — [quote/evidence + URL] — Maps to Pocket CEO capability: [X]
- [Gap 2] — ...
```

---

## Lane C — Competitor Offerings

**Goal:** 5 AI-agency or automation-provider landing pages serving this niche. Extract: their angle, headline, pricing hints, CTA, capability list.

### Source Mix (Lane C)

| Source | Command | Extract |
|--------|---------|---------|
| Firecrawl search | `firecrawl search "AI automation for [niche]" --limit 10` | Agency URLs |
| Firecrawl search | `firecrawl search "[niche] AI agency" --limit 10` | Direct competitors |
| Firecrawl search | `firecrawl search "voice agent for [niche]"` or `"lead automation for [niche]"` | Capability-specific competitors |
| Landing-page scrape | `firecrawl scrape "[agency-url]" --only-main-content` | Headline, positioning, capabilities |
| AI extract on LP | `firecrawl scrape "[agency-url]" -Q "What specific services do they offer? What's the pricing if mentioned? What's the headline promise?"` | Structured summary (5 credits) |

**Meta research (Facebook Ads Library):**
```bash
# Check if a competitor runs Meta ads
firecrawl search "facebook.com/ads/library [competitor-name]" --limit 3
```

**Output structure for Phase 2 synthesis:**
```
Competitor: [Name]
URL: [url]
Headline: "[exact]"
Capabilities pitched: [list]
Pricing signal: [range or "not disclosed"]
Angle: [e.g., "speed-to-lead for plumbers"]
Whitespace-observation: [what they DON'T cover]
```

**Whitespace is the deliverable.** Knowing what 5 competitors push helps us position Pocket CEO away from commodity offers.

---

## File I/O Convention (Phase 1)

Each lane writes to its own temp file to avoid concurrent-write conflicts:

```
/tmp/niche-research/<slug>/
├── lane-a-pain.md
├── lane-b-tools.md
└── lane-c-competitors.md
```

Slug format: lowercase, kebab-case, includes geo. Examples: `recruiting-firms-au`, `marketing-agencies-dach`, `electricians-usa`.

```bash
mkdir -p /tmp/niche-research/<slug>/
```

---

## Quality Floor

Before moving to Phase 2, each lane file must have:

- **Lane A:** ≥ 8 pain points, ≥ 3 verbatim quotes with URLs
- **Lane B:** ≥ 5 tools identified, ≥ 3 gaps with supporting evidence
- **Lane C:** ≥ 5 competitor landing pages scraped, each with headline + capability list

**If floor not met:** rerun the weakest query with a deeper Perplexity model OR flag `[DATA GAP]` in synthesis. Never pad with hallucinations.

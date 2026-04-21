#!/usr/bin/env bash
# preflight.sh — Tool health check for niche-research skill.
# Runs in <30s. Verifies Firecrawl credits, OpenRouter wrapper, optional Apify.
# Exit codes:
#   0 = all green
#   1 = firecrawl below threshold (abort or ask user)
#   2 = perplexity wrapper broken (abort, fallback to WebSearch)
#   3 = apify missing (non-fatal, skip Lane A's optional Reddit-deep)

set -u

THRESHOLD_FIRECRAWL_CREDITS="${THRESHOLD_FIRECRAWL_CREDITS:-30}"
ETR_DIR="${ETR_DIR:-$HOME/Desktop/escapedtherat-v2}"

RED=$'\033[0;31m'
GREEN=$'\033[0;32m'
YELLOW=$'\033[0;33m'
RESET=$'\033[0m'

pass() { printf "  %s✓%s %s\n" "$GREEN" "$RESET" "$1"; }
warn() { printf "  %s!%s %s\n" "$YELLOW" "$RESET" "$1"; }
fail() { printf "  %s✗%s %s\n" "$RED" "$RESET" "$1"; }

echo "niche-research preflight"
echo "========================"

# ----- 1. Firecrawl -----
echo
echo "[1/3] Firecrawl"
if ! command -v firecrawl >/dev/null 2>&1; then
    fail "firecrawl CLI not installed"
    exit 1
fi

FC_STATUS=$(firecrawl --status 2>&1 || true)
if echo "$FC_STATUS" | grep -qi "error\|unauthor\|invalid"; then
    fail "firecrawl auth error:"
    echo "$FC_STATUS" | sed 's/^/    /'
    exit 1
fi

# Parse remaining credits. Firecrawl v1.9+ shows "Credits: USED / TOTAL (X% left)".
# Extract percentage-left first (most reliable), fallback to "N credits remaining" format.
CLEAN=$(echo "$FC_STATUS" | sed $'s/\033\[[0-9;]*m//g')
PCT_LEFT=$(echo "$CLEAN" | grep -oE '[0-9]+%[[:space:]]*left' | head -1 | grep -oE '[0-9]+' | head -1 || echo "")
USED_TOTAL=$(echo "$CLEAN" | grep -iE 'credits?:?[[:space:]]*[0-9]+[[:space:]]*/[[:space:]]*[0-9]+' | head -1)
LEGACY_CREDITS=$(echo "$CLEAN" | grep -oEi '[0-9]+[[:space:]]*credits?[[:space:]]*(remaining|left|available)' | head -1 | grep -oE '[0-9]+' | head -1 || echo "")

CREDITS=""
if [ -n "$USED_TOTAL" ]; then
    USED=$(echo "$USED_TOTAL" | grep -oE '[0-9]+' | sed -n '1p')
    TOTAL=$(echo "$USED_TOTAL" | grep -oE '[0-9]+' | sed -n '2p')
    if [ -n "$USED" ] && [ -n "$TOTAL" ]; then
        CREDITS=$((TOTAL - USED))
    fi
fi
if [ -z "$CREDITS" ] && [ -n "$LEGACY_CREDITS" ]; then
    CREDITS="$LEGACY_CREDITS"
fi
if [ -z "$CREDITS" ] && [ -n "$PCT_LEFT" ] && [ "$PCT_LEFT" = "0" ]; then
    CREDITS=0
fi

if [ -z "$CREDITS" ]; then
    warn "could not parse credits from firecrawl --status. Raw output:"
    echo "$CLEAN" | sed 's/^/    /'
    warn "proceeding — verify manually"
elif [ "$CREDITS" -lt "$THRESHOLD_FIRECRAWL_CREDITS" ]; then
    fail "firecrawl credits ($CREDITS) below threshold ($THRESHOLD_FIRECRAWL_CREDITS)"
    echo "    top up, switch account (firecrawl logout && firecrawl login), or set FIRECRAWL_API_KEY env var"
    exit 1
else
    pass "firecrawl OK — $CREDITS credits"
fi

# ----- 2. Perplexity wrapper -----
echo
echo "[2/3] Perplexity (OpenRouter wrapper)"
WRAPPER="$ETR_DIR/scripts/perplexity-query.py"
if [ ! -f "$WRAPPER" ]; then
    fail "wrapper not found at $WRAPPER"
    exit 2
fi

# Tiny test query — cheapest model, minimal tokens
TEST_OUT=$(python3 "$WRAPPER" --max-tokens 50 "Reply with the single word: ping" 2>&1 || true)
if echo "$TEST_OUT" | grep -qiE "error|401|403|quota|invalid.*key"; then
    fail "perplexity wrapper returned error:"
    echo "$TEST_OUT" | head -5 | sed 's/^/    /'
    exit 2
fi

if echo "$TEST_OUT" | grep -qi "ping\|pong\|hello\|ok"; then
    pass "perplexity wrapper OK"
else
    warn "perplexity response ambiguous — raw:"
    echo "$TEST_OUT" | head -3 | sed 's/^/    /'
    warn "proceeding anyway — verify first Lane 1 call works"
fi

# ----- 3. Apify (optional) -----
echo
echo "[3/3] Apify (optional)"
APIFY_WRAPPER="$ETR_DIR/scripts/social-scrape.py"
if [ ! -f "$APIFY_WRAPPER" ]; then
    warn "social-scrape.py not found at $APIFY_WRAPPER — skipping Reddit-deep lane"
    APIFY_STATUS=3
else
    # Just check if the env var is loadable by the script — don't actually scrape
    if grep -q "APIFY_API_TOKEN" "$APIFY_WRAPPER" 2>/dev/null; then
        if [ -f "$ETR_DIR/.env.local" ] && grep -q "^APIFY_API_TOKEN=" "$ETR_DIR/.env.local" 2>/dev/null; then
            pass "apify token present — Reddit-deep lane available"
            APIFY_STATUS=0
        else
            warn "APIFY_API_TOKEN not in $ETR_DIR/.env.local — Reddit-deep lane skipped (non-fatal)"
            APIFY_STATUS=3
        fi
    else
        warn "social-scrape.py exists but no APIFY_API_TOKEN reference — skipping check"
        APIFY_STATUS=3
    fi
fi

# ----- Summary -----
echo
echo "========================"
echo "preflight summary"
if [ "${APIFY_STATUS:-0}" = "3" ]; then
    echo "  core tools: ready (firecrawl + perplexity)"
    echo "  apify: skipped — Lane A will use Firecrawl + Perplexity only for Reddit signals"
    exit 0
fi
echo "  all tools ready"
exit 0

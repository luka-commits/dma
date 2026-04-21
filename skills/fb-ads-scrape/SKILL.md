---
name: fb-ads-scrape
description: |
  Scrape businesses currently running Facebook Ads + personalize DMs for Foot-in-the-Door outreach (DMA). Given a keyword + country (optional location), runs the local FB-Ads-Library → FB Page enrich → website scrape → AI summary pipeline, outputs enriched leads as JSON + CSV to `projects/dma/outbound/`, then can generate personalized German DMs (opener + Loom-drop + 2 follow-ups) from a manually-curated CSV. Also supports optional phone-enrichment (Impressum-scrape) for cold-calling workflows. Use when the user says "scrape FB ads for [keyword]", "find leads running ads in [niche]", "/fb-ads-scrape [keyword] [country]", "enrich phones for [csv]", or asks to "personalize DMs from [csv]". Three entry points: `lead_finder.py` (scrape), `personalize_dms.py` (DMs), `enrich_phones.py` (phone backfill).
allowed-tools:
  - Bash(python3 *)
  - Bash(cd *)
  - Bash(ls *)
  - Bash(cat *)
  - Bash(test *)
  - Bash(mkdir *)
  - Read
  - Write
  - Edit
  - Grep
  - Glob
---

# FB-Ads Lead Scraper + DM Personalizer

Tool-set für Track-2/4 Outreach gegen Firmen die aktiv Facebook Ads schalten.

## Entry Points

**Tool-Verzeichnis:** `~/Desktop/LifeOS/projects/felipe/tools/facebook-ads-scraper/`

### 1. Scraping (`lead_finder.py`)

Facebook Ads Library → lokale Firmen → FB Page enrich → Website scrape → Haiku-Summary + ad_topic + short_name → enriched leads.

```bash
cd ~/Desktop/LifeOS/projects/felipe/tools/facebook-ads-scraper
python3 lead_finder.py --keyword "Zahnarzt" --location "München" --country DE --max_ads 100
```

**Immer zuerst `--dry-run` laufen lassen** um die FB Ads Library URL zu prüfen bevor Apify Kosten entstehen. Default zeigt der Runner einen interaktiven Confirm-Prompt — mit `--yes` überspringbar.

Args:
- `--keyword` (required): `Zahnarzt`, `Solaranlage`, etc.
- `--country` (required): ISO — `DE`, `AT`, `CH`, `US`, `GB`, `AU`
- `--location` (optional): Stadt wird an Keyword angehängt
- `--max_ads` (default 100): Apify cost ~$0.75 / 1000 Ads
- `--dry-run`: URL zeigen, kein Apify-Call
- `--yes`: Confirm-Prompt skippen
- `--no-summary` / `--no-fb-enrich` / `--no-website`: Pipeline-Steps skippen

Output: `projects/dma/outbound/{YYYY-MM-DD}_{keyword}-{location}.{json,csv}`.

CSV-Spalten enthalten `relevance_flag` (PRIMARY / REVIEW / FOREIGN), `short_name`, `ad_topic`, `ad_text`, `business_summary`.

### 2. DM-Personalisierung (`personalize_dms.py`)

Zwei-Phasen-Flow (single command, smart).

```bash
python3 personalize_dms.py --csv ../../outbound/2026-04-19_zahnarzt-münchen.csv
```

**Phase 1 (Prep)** — Erster Run auf Raw-CSV:
- Fügt `approach`, `loom_url`, `ask_location` Spalten hinzu
- Auto-füllt `ask_location` per-Lead via Haiku (Nachbar-Stadt basierend auf Adresse/Summary/Company-Name/Phone)
- FOREIGN Leads werden übersprungen
- Schreibt zurück in selbe CSV; printed Instructions und exit

**Manueller Schritt** — User editiert CSV:
- `approach`: `kai` (schwache Website) / `jordan` (gute Website) / `skip`
- `loom_url`: URL des Per-Lead Looms (nicht nötig für `skip`)

**Phase 2 (Generate)** — Re-run derselben command:
- Substituiert Placeholders in 4 DM-Templates
- Output: `{basename}_dms.csv` mit copy-paste-ready Messages (`day_0_msg_1`, `day_0_msg_2`, `day_2_msg`, `day_5_msg`)

Templates liegen in `dm-templates.md` — Source of Truth für Foot-in-the-Door Opener + Loom-Drop.

### 3. Phone-Enrichment (`enrich_phones.py`) — optional, on-demand

Füllt fehlende `phone` Spalten via Impressum/Kontakt-Scrape. Nutze das wenn du auf Cold-Call-Motion umsteigen willst. Scrape-Pipeline zieht Phones nur lückenhaft — dieser Step backfillt gezielt.

```bash
# alle rows ohne phone
python3 enrich_phones.py --csv ../../outbound/<file>.csv

# nur rows die du anrufen willst (vorher in CSV `approach=call` setzen)
python3 enrich_phones.py --csv ... --only-approach call

# nur PRIMARY leads
python3 enrich_phones.py --csv ... --only-flag PRIMARY
```

Impressum ist bei DE-Firmen Pflicht → ~90% Hit-Rate. Keine API-Credentials nötig (nur HTTP).

## Rules

1. **Immer `--dry-run` zuerst** — URL prüfen bevor Apify Cost anfällt.
2. **FB Ads Library `country=DE` filtert den Ad-Serving-Country, nicht die Firmen-Herkunft.** Non-DE Firmen die INS DACH werben (Dental-Tourism etc.) kommen durch → landen auf `relevance_flag=FOREIGN` und werden in Phase-1-Prep geskippt.
3. **Nie die raw CSV überschreiben** — `personalize_dms.py` schreibt `_dms.csv` als neue Datei.
4. **Keine Loom-URL erfinden.** Wenn `loom_url` leer ist, wird die Row übersprungen (außer `approach=skip`).

## Credentials

`APIFY_API_TOKEN` + `ANTHROPIC_API_KEY` in `~/.config/credentials.env`. Fail-fast wenn eines fehlt.

## Referenz

Detaillierte Doku: `projects/dma/tools/facebook-ads-scraper/scrape_facebook_ads.md`

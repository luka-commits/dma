# LinkedIn Job Pipeline — DMA Lead Scraper

**Ursprung:** Ruby Job Pipeline (Pocket CEO) — angepasst für DMA-Outreach.

## Konzept

Firmen, die eine Stelle ausschreiben, die DMA abdeckt, sind warme Leads — sie suchen aktiv jemanden für genau die Rolle, die ein digitaler Mitarbeiter übernehmen kann.

```
LinkedIn-Stellenanzeige "Assistenz gesucht"
    → DMA Ops-Mitarbeiter ist die Antwort

LinkedIn-Stellenanzeige "Support-Mitarbeiter gesucht"
    → DMA Support-Mitarbeiter ist die Antwort
```

Das Tool scrapt LinkedIn nach Keywords (Stellentitel), enumeriert die ausschreibenden Firmen, und liefert eine Lead-Liste für Cold Outreach.

## Target-Keywords (DMA-Rollen)

| Rolle | Keywords |
|-------|---------|
| Support-Mitarbeiter | "Kundenbetreuer", "Support-Mitarbeiter", "Kundenservice", "Empfang" |
| Ops-Mitarbeiter | "Assistenz", "Office Manager", "Teamassistenz", "Bürokraft" |
| Backend-Mitarbeiter | "Datenpflege", "Sachbearbeiter", "Data Analyst" |
| Sales-Mitarbeiter | "Vertriebsassistenz", "SDR", "Inside Sales", "Lead Generation" |
| Marketing-Mitarbeiter | "Social Media Manager", "Content Manager", "Marketing-Assistent" |

Geo: Deutschland (DE) — ggf. filtern nach Region (Bayern, NRW, etc.)

## Setup

```bash
pip install -r requirements.txt
playwright install chromium
```

.env:
```
APIFY_API_TOKEN=apify_api_...
```

## Flow

### 1. Scrape

```bash
python run.py --keyword "Kundenservice" --country DE --max_ads 100
```

Output: output/jobs_YYYY-MM-DD.json mit Firmen, die gerade für die Ziel-Rolle ausschreiben.

### 2. Scoring (Claude Session)

Claude macht:
1. jobs_YYYY-MM-DD.json lesen
2. Jeden Eintrag gegen DMA-Fit scoren (Firmengröße, Branche → passt DMA oder nicht?)
3. Top-Leads → output/leads_YYYY-MM-DD.csv

### 3. Outreach

Top-Leads → personalisierte DM/Cold Email:
- Hook: "Ihr sucht gerade [Rolle] — wir haben einen digitalen Mitarbeiter, der das ab Tag 1 übernimmt."

## Anpassungsbedarf (TODO)

| Datei | Original-Zweck | DMA-Anpassung |
|-------|---------------|---------------|
| scraper.py | Jobs nach Keyword scrapen | Unverändert — Keywords anpassen |
| run.py | Orchestriert Scrape + Summary | Output-Pfad anpassen |
| summary_generator.py | Tages-Summary für Bewerbungen | Umschreiben → Lead-Summary |
| bundle_writer.py | Bewerbungs-PDFs generieren | Nicht relevant — weglassen |
| submit_log.py | Log für eingereichte Bewerbungen | Auf kontaktierte Leads umbauen |

## Kosten

- Apify: ~$0.01 pro Scrape-Run
- Claude: $0 (Subscription)

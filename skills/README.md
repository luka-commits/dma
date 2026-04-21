# DMA · Claude Skills

Kopien der relevanten Claude Skills für das DMA-Projekt. Ursprung: `~/Desktop/LifeOS/.claude/skills/` (Luka's globaler Skill-Pool). Angepasst auf DMA-Pfade und -Branding.

## Enthaltene Skills

| Skill | Invocation | Zweck |
|-------|-----------|-------|
| `niche-research` | `/niche-research <niche> <geo>` | Evidence-based Niche-Deep-Dive für Cold Email — Pain Points → Offer → Email-Sequence |
| `offer-builder` | `/offer-build <problem>` oder `/offer-build audit <text>` | Offer-Formel (ROI × Trust / Friction) aufbauen oder bestehende Copy auditieren |
| `fb-ads-scrape` | `/fb-ads-scrape <keyword> <country>` | FB Ads Library scrapen → warme Leads (Firmen mit Ads-Budget) + DM-Templates |
| `process-transcript` | (aus Kontext aufrufen) | Meeting-/Call-Transcripts verarbeiten → Decisions, Action Items, Open Questions |

## Tools (in `../tools/`)

| Tool | Zweck |
|------|-------|
| `linkedin-job-pipeline/` | LinkedIn-Stellenanzeigen scrapen → Firmen, die gerade für DMA-Rollen suchen = warme Leads. Angepasst auf DMA-Outreach (ursprünglich: Bewerbungs-Pipeline). Siehe `README.md` im Tool-Ordner. |

## Usage

Skills werden als Slash-Commands in Claude Code invoked — entweder aus diesem Ordner oder global wenn in `~/.claude/skills/` installiert.

Für das DMA-Repo: Skills liegen hier im Ordner und können direkt in Claude Code genutzt werden wenn ihr das Repo als Working Directory öffnet.

## Pfad-Konventionen (DMA)

Skills erwarten folgende Ordnerstruktur (werden automatisch angelegt):

```
projects/dma/
  niches/          ← niche-research Output
  outbound/        ← fb-ads-scrape Leads (JSON/CSV)
  offer-portfolio/ ← offer-builder Output
  tools/
    facebook-ads-scraper/  ← fb-ads-scrape Tool-Code
```

## Anpassungen gegenüber Original

- Alle `projects/pocket-ceo/` Pfade → `projects/dma/`
- Branding: "Pocket CEO" → "DMA"
- Capability-Matrix-Referenzen: auf DMA-Rollen-Taxonomie (Ops/Marketing/Backend/Support/Sales/Spezialist) angepasst

## Reference-Dateien

`niche-research/references/` enthält noch Pocket-CEO-Branding in den Inhalts-Texten (generalist-playbook.md, nick-saraev-framework.md, offer-fit.md) — das sind inhaltliche Referenzen, kein ausführbarer Code. Bei Bedarf anpassen wenn ihr eigene Offer-Fit-Matrix aufbaut.

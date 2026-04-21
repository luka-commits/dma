# DMA — Digitale Mitarbeiteragentur

> "Eure offenen Mitarbeiter-Rollen ersetzen wir durch digitale Mitarbeiter."

Für deutschen Mittelstand. 6 Rollen: Ops · Marketing · Backend · Support · Sales · Spezialist.

---

## Repo-Struktur

```
dma/
  lp/           ← Landing Page (HTML/CSS, DE default + EN toggle)
  workspace/    ← Claude-Workspace: Kontext, Dashboard, Positioning, Persona
  skills/       ← Claude Skills für Outreach + Research
  tools/        ← LinkedIn Lead-Pipeline
```

## lp/ — Landing Page

Statisches HTML. DE-Default, EN-Toggle. Noch nicht deploy-ready — Platzhalter ersetzen zuerst:

- `TODO-felipe@domain.tld` → eigene Email
- `TODO-felipe-formspree-id` → eigener Formspree-Account
- `TODO-felipe-demo-url` → eigene Demo-App
- `assets/logomark-placeholder.png` → finales Logo

Deploy: Vercel → `lp/` als Root.

## workspace/ — Claude-Kontext

| Datei | Inhalt |
|-------|--------|
| `CLAUDE.md` | Workspace-Regeln, Framing-Disziplin, Session-Start |
| `felipe.md` | Dashboard: Status, Open Decisions, Next Actions |
| `landing-page-brief.md` | Positioning, 6 Rollen-Taxonomie, Messaging-Pillars |
| `persona.md` | Visueller Archetyp + 6 Rollen-Variationen + Image-Gen-Prompts |

## skills/ — Claude Skills

In Claude Code invokierbar. Pfade auf `projects/dma/` angepasst.

| Skill | Invocation |
|-------|-----------|
| `niche-research` | `/niche-research <niche> DE` |
| `offer-builder` | `/offer-build <problem>` |
| `fb-ads-scrape` | `/fb-ads-scrape <keyword> DE` |
| `process-transcript` | (automatisch bei Transcripts) |

## tools/ — LinkedIn Lead-Pipeline

`tools/linkedin-job-pipeline/` scrapt LinkedIn nach Stellenanzeigen für DMA-Zielrollen (Assistenz, Kundenservice etc.) → warme Leads für Cold Outreach.

Siehe `tools/linkedin-job-pipeline/README.md`.

---

**Setup:** `APIFY_API_TOKEN` in `.env` (nicht committen).

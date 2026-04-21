# CLAUDE.md — Felipe (DMA · Digitale Mitarbeiteragentur)

**Brand:** **DMA** (Kurzmarke) · Descriptor: **Digitale Mitarbeiteragentur**

**Felipe's Agentur** = eigene Agency (Felipe als Founder, Luka als Tech-Partner im Hintergrund). Zielmarkt: deutscher Mittelstand. Positionierung: **"Eure Mitarbeiter-Rollen ersetzen wir durch digitale Mitarbeiter"** — funktionsbezogen: **Ops, Marketing, Backend, Support, Sales, Spezialist** (6. Rolle, für Custom-Sonderfälle).

**Aktueller Status + Next Steps → `felipe.md`**

## Die Menschen

- **Felipe** (Deutschland): Founder, Sales, Delivery-Lead, Client-Handling. Automation-Erfahrung aus gemeinsamen Projekten (X-Press mit Luka).
- **Luka** (noch Sydney → Deutschland ab Apr 2026): Tech-Partner, Code, Pipelines, LP-Support. Nicht operativ in Felipes Agency — unterstützt Setup.

## Phase

**Setup** (Apr 2026). Arbeitsname: "Digitale Mitarbeiteragentur". Finaler Brand + Domain noch offen.

Ein Track initial: Agency-LP live bringen, dann ein Pilot-Kunde landen, dann Sales-Motion skalieren (LinkedIn oder Cold Email — je nachdem was Felipe leichter fährt).

## Framing-Regel (kritisch)

**Nicht "AI Infrastructure" / "Production AI" — sondern "Digitaler Mitarbeiter".** Für deutsche Mittelständler, die nicht in AI-Buzzwords denken. Jede Capability wird als Rolle gerahmt:
- Ops-Mitarbeiter (Koordination, Termine, Reporting)
- Marketing-Mitarbeiter (Content, Ads, Reporting)
- Backend-Mitarbeiter (Daten, Integrations, interne Tools)
- Support-Mitarbeiter (Inbound, Tickets, FAQ)
- Sales-Mitarbeiter (Outbound, Discovery, CRM)
- **Spezialist** — Custom-Sonderfälle (Legacy-Systeme, Branchen-Workflows, on-premise/industriell). Kein Schubladen-Mitarbeiter; fixer Scope, fixer Preis.

Details in `landing-page-brief.md`. Visuelle Identität aller Rollen in `persona.md`.

## Projektstruktur

```
projects/felipe/
  CLAUDE.md                ← Kontext + Regeln (diese Datei)
  felipe.md                ← Dashboard: Phase, LP-Status, Next Actions, Open Decisions
  skills.md                ← welche globalen Skills für Felipe relevant sind + Invocation
  landing-page-brief.md    ← Positioning-Dokument (Rollen-Taxonomie, Messaging-Pillars)
  persona.md               ← Visuelle Identität: Archetyp + 6 Rollen + Image-Prompts + Animation-Direction
```

Der LP-Code selbst lebt außerhalb: `~/Desktop/digitale-mitarbeiteragentur-lp/` (Fork von Pocket-CEO Agency-LP).

## Pocket-CEO-Assets — was wir übernehmen

Luka's Pocket-CEO-Repo (`projects/pocket-ceo/`) hat wiederverwendbare Bausteine. Wir kopieren nur, wenn Felipe eine konkrete Motion startet — kein premature Cloning.

| Asset | Location | Wann forken |
|-------|----------|-------------|
| Agency Landing Page | `~/Desktop/pocket-ceo/agency-lp/` | **JETZT** (Fork → `~/Desktop/digitale-mitarbeiteragentur-lp/`) |
| LinkedIn Job-Pipeline | `projects/pocket-ceo/tools/job-pipeline/` | Wenn Felipe LinkedIn-Motion startet |
| Cold-Email-Pipeline | `projects/pocket-ceo/tools/cold-email-pipeline/` | Wenn Felipe Cold-Email-Motion startet |
| FB-Ads-Scraper | `projects/pocket-ceo/tools/facebook-ads-scraper/` | Wenn Felipe Lead-Listen via FB-Ads braucht |
| Lead-Scraper | `projects/pocket-ceo/tools/lead-scraper/` | Wenn Felipe Apollo-Leads braucht |

## Skills — global verfügbar

Alle Skills liegen in `~/.claude/skills/` und sind aus jedem Projekt aufrufbar. Felipe muss nichts kopieren. Details + Invocation: `skills.md`.

Relevant: `niche-research`, `offer-builder`, `fb-ads-scrape`, `process-transcript`.

NICHT relevant: `pocket-ceo-sync` (hardcoded auf Pocket-CEO-Ordnerstruktur).

## Save Rules

| Was | Wohin |
|-----|-------|
| Status, Next Actions, Open Decisions | `felipe.md` |
| LP-Positioning, Rollen-Taxonomie, Messaging | `landing-page-brief.md` |
| Voice-Notes / Felipe-Calls | `transcripts/YYYY-MM-DD-HHMM.md` (Ordner anlegen wenn erste Aufnahme kommt) |
| Client-Kontakte / Leads | `clients.md` (anlegen wenn erste Leads kommen) |
| Learnings (freelancing/sales) | LifeOS `../../learnings/freelancing.md` (nicht projektspezifisch) |

## Arbeitsprinzipien

1. **Lean over complete** — 1 Track initial, nicht 5. Wenn Felipe eine Niche fixiert, legen wir Track-Struktur an.
2. **Framing-Disziplin** — Immer "digitaler Mitarbeiter", nie "AI agent" oder "KI-System" in Client-facing Copy. Deutsche Unternehmer. Brand = **DMA**, Descriptor = **Digitale Mitarbeiteragentur**.
3. **Felipe first** — Lukas Assets dienen Felipes Agency. Wenn Assets nicht 1:1 passen, anpassen (nicht Felipe zwingen, Pocket-CEO-Logik zu übernehmen).
4. **Deutsch primär** — LP ist DE-default, Client-Kommunikation auf Deutsch, Code/Dokumentation englisch ok.

## Session Start

Beim Öffnen dieses Ordners:
1. `felipe.md` lesen (Phase, Next Actions, Open Decisions)
2. Wenn an LP gearbeitet wird: `landing-page-brief.md` + `~/Desktop/digitale-mitarbeiteragentur-lp/` zusätzlich
3. Bei Voice-Notes / neuem Input von Felipe → `process-transcript` Skill

**Task-Schema** (simpler als Pocket-CEO, da 1 Track):
```markdown
## Open Tasks

- [ ] Task description **@felipe** (since: 2026-04-21)
- [ ] Task description **@luka** (since: 2026-04-21)
- [x] Done task **@felipe** (done: 2026-04-20)
```

## Referenzen

- LifeOS-Root: `~/Desktop/LifeOS/` — `CLAUDE.md`, `MEMORY.md`
- Pocket-CEO (Lukas paralleles Projekt): `~/Desktop/LifeOS/projects/pocket-ceo/` — als Referenz für Agency-Struktur, NICHT als Vorlage 1:1 (anderes Positioning)
- Agency-LP-Source: `~/Desktop/pocket-ceo/agency-lp/` — Original (nicht ändern)
- Felipe's Agency-LP-Fork: `~/Desktop/digitale-mitarbeiteragentur-lp/`

# Skills — Felipe's Agentur

Alle Skills liegen in `~/.claude/skills/` (global, für alle Projekte verfügbar). Kein physisches Kopieren nötig — einfach in Claude aus diesem Ordner heraus invoken.

## Direkt relevant

| Skill | Zweck | Invocation | Wann nutzen |
|-------|-------|------------|-------------|
| **niche-research** | Evidence-based Niche-Deep-Dive: Pain Points → Offer → Email-Sequence. HITL-Gate nach Phase 2 Synthesis, nie end-to-end. | `/niche-research <niche> <geo>` z.B. `/niche-research "Handwerk Dach" DE` | Wenn Felipe eine neue Ziel-Niche für Cold Email oder LP-Fork evaluiert |
| **offer-builder** | Formula-driven Offer-Builder (Nick Saraev: ROI × Trust / Friction). Build-Mode: Offer neu bauen. Audit-Mode: bestehende Offer roasten + fixen. | `/offer-build <problem>` oder `/offer-build audit <text>` | Wenn Felipe ein neues Offer formuliert (Setup + Retainer Copy) oder bestehende Copy prüfen will |
| **fb-ads-scrape** | Facebook Ads Library scrapen (Keyword + Land) → Firmen die schon Ads fahren → enriched Leads + personalisierte DM-Templates | `/fb-ads-scrape <keyword> <country>` | Wenn Felipe warme Leads sucht (Firmen, die schon in Marketing investieren → Budget vorhanden) |
| **process-transcript** | Meeting-Transcripts verarbeiten — Decisions, Action Items, Open Questions extrahieren | Läuft auf `transcripts/`-Ordner | Nach Felipe-Calls / Pilot-Kunden-Discovery-Calls |

## Situativ relevant

| Skill | Zweck | Wann nutzen |
|-------|-------|-------------|
| **weasyprint** | HTML → PDF (z.B. für Proposals, Walk-in-Leaflets) | Wenn Felipe Proposal-PDFs oder Client-Deliverables druckt |
| **d2-diagrams** | D2-Diagramme für Workflow-Visualisierungen | Client-facing Dokumentation, "so läuft euer digitaler Mitarbeiter" |
| **supadata** | Video-Transcripts + Web-Research | Wenn Felipe einen Competitor oder Content-Source deepdiven will |
| **firecrawl** (+ Varianten) | Web-Scraping für Research / Lead-Enrichment | Wenn `fb-ads-scrape` nicht reicht — generisches Scraping |

## NICHT relevant (Pocket-CEO-spezifisch)

- **pocket-ceo-sync** — hardcoded auf Pocket-CEO-Ordnerstruktur (5 Tracks, Niche-Pipeline). Wenn Felipe irgendwann mehrere Tracks + Dashboard-Sync braucht, bauen wir einen dünnen `felipe-sync` nach demselben Muster. Aktuell overkill (1 Track).

## Skill-Invocation-Beispiele

**Niche-Research für Pilot-Niche**:
```
/niche-research "Dachdecker" DE
```
→ Output landet standardmäßig in Pocket-CEOs `4-solutions/niches/` — für Felipe ggf. Output-Pfad überschreiben oder einfach nach Abschluss rüber-movieren nach `projects/felipe/niches/<slug>.md`.

**Offer für Felipe's erste Rolle**:
```
/offer-build "Kleinbetrieb sucht Empfangskraft — findet keine, will keine bezahlen"
```
→ gibt dir Offer-Formula-Output (Outcome + Time + Risk-Reversal + CTA) für den "Digitalen Support-Mitarbeiter".

**FB-Ads-Scrape für Warmleads**:
```
/fb-ads-scrape "Handwerker" DE
```
→ CSV + DM-Template-Liste von Handwerkern, die aktuell Ads fahren.

## Notes

- Skills laufen projektagnostisch — keine Felipe-Spezifika in Skill-Code nötig.
- Falls Output standardmäßig in `projects/pocket-ceo/` landet, nach Lauf einfach in `projects/felipe/` verschieben oder Output-Path explizit angeben.
- Wenn neue Skills gebraucht werden (z.B. ein Felipe-spezifischer Digital-Mitarbeiter-Rollen-Generator), legen wir sie in `~/.claude/skills/` an, damit sie global verfügbar bleiben.

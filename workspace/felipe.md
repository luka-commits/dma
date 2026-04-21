# Felipe — DMA (Digitale Mitarbeiteragentur)

**Last updated**: 2026-04-21 · **Phase**: Setup · **Brand**: **DMA** · **Descriptor**: Digitale Mitarbeiteragentur

Felipe's eigene Agentur. Positioning: "Eure Mitarbeiter-Rollen ersetzen wir durch digitale Mitarbeiter" — für deutschen Mittelstand, funktionsbezogen (Ops/Marketing/Backend/Support/Sales + **Spezialist** für Sonderfälle). Luka unterstützt Tech-Setup, Felipe fährt Sales + Delivery.

## This Week — Top Actions

- [x] LP-Fork + Reframe auf "digitale Mitarbeiter"-Positioning **@luka** (done: 2026-04-21)
- [x] Positioning-Doc + Rollen-Taxonomie finalisieren **@luka** (done: 2026-04-21)
- [x] LP-Struktur: Build + Demos zusammengeführt, USP als Stepper **@luka** (done: 2026-04-21)
- [x] Brand auf DMA festgelegt, Spezialist als 6. Rolle eingebaut **@luka** (done: 2026-04-21)
- [x] Persona-Dokument angelegt (Archetyp + Prompts + Animation-Direction) **@luka** (done: 2026-04-21)
- [ ] LP an Felipe zum Review schicken **@luka** (waiting-for: Felipe-Feedback)
- [ ] Persona-Entscheidungen treffen (Gender, Name, Stil) **@felipe** (since: 2026-04-21)
- [ ] Domain prüfen + kaufen **@felipe** (since: 2026-04-21)

## Status

| Bereich | Status | Notes |
|---------|--------|-------|
| Brand-Name | 🟢 DMA festgelegt | Kurzmarke "DMA", Descriptor "Digitale Mitarbeiteragentur" — final in LP übernommen |
| Domain | ⚪ Offen | — |
| Logo | ⚪ Offen | Platzhalter in LP bis Felipe hat |
| Landing Page | 🟡 In Arbeit | Fork + Reframe diese Session, Platzhalter-Branding, nicht deploybar bis Felipe-Assets da |
| Pilot-Kunde | ⚪ Nicht gestartet | Nach LP-Live + Sales-Motion-Entscheidung |
| Sales-Motion | ⚪ Offen | LinkedIn vs. Cold Email — Felipe entscheidet nach LP-Review |

## Open Decisions

Muss Felipe treffen (oder gemeinsam):

1. **Domain**: DMA-Kurzmarke steht — welche Domain? `dma.de` (vermutlich teuer/vergeben), `dma-agentur.de`, `digitale-mitarbeiteragentur.de`, `dma.kollegen.de`? Vorab whois prüfen.
2. **Welche Rolle zuerst?** — Ops (höchste Nachfrage), Marketing (beste Demo-Story), Support (einfachster Proof), Sales (schnellster ROI), **Spezialist** (höchstes Ticket aber Case-by-Case). Bestimmt erste Demo + erste Niche.
3. **Ziel-Niche**: Welche Branche zuerst? (Handwerk, Agenturen, B2B-Dienstleister, E-Com...) — beeinflusst Rollen-Mix und Preispunkt.
4. **Persona-Entscheidungen** (siehe `persona.md`): Gender-Strategie (eine Person, zwei, rotiert?), finaler Archetyp-Name, Stil (Photo-Realistic empfohlen vs. Illustration).
5. **Preispunkt**: Setup-Fee + Retainer. Pocket-CEO-Referenz: €4.5k Setup + €2k/mo (AIOS). Spezialist separat scoped (höher).
6. **Sales-Motion**: LinkedIn vs. Cold Email vs. Empfehlungen + LinkedIn-Content. Pocket-CEO-Tools forken, wenn entschieden.
7. **Founder-Credentials**: Was kommt in Team-Section? LinkedIn-Profil, Bio, Foto, Erfolge.
8. **Legal**: Impressum, Datenschutz, AGB. DSGVO kritisch da DACH-Zielgruppe.
9. **Formspree-Endpoint**: eigener Account (LP-Form geht sonst an Pocket-CEO).
10. **Logo**: Wordmark „DMA" reicht für MVP, oder Symbol dazu?

## Landing Page — State

- **Repo**: `~/Desktop/digitale-mitarbeiteragentur-lp/` (geforkt von Pocket-CEO Agency-LP; Folder-Rename folgt Domain-Entscheidung)
- **Default-Sprache**: DE (EN-Toggle bleibt, 221 i18n-Keys in 3-Sprache-Parität)
- **Brand**: DMA (kurz) + Descriptor "Digitale Mitarbeiteragentur"
- **Sections (final geklärt)**:
  - Build + Demos **zusammengeführt** — pro Rolle links Info, rechts Demo-Karte
  - 6 Rollen: Support · Ops · Backend · Sales · Marketing · **Spezialist** (Accent-Farbe burnt-orange, Custom-Sonderfall)
  - USP = **Stepper** (Click-through, nicht Karten-Grid) — 5 Standards mit großen Visualisierungs-Platzhaltern
- **Branding-TODOs** (Platzhalter, Felipe ersetzen):
  - Logo (`assets/logomark-placeholder.png` — DMA-Wordmark reicht ggf.)
  - Email (`TODO-felipe@domain.tld`)
  - Formspree-ID (`TODO-felipe-formspree-id`)
  - Demo-App-URL (`TODO-felipe-demo-url`)
  - Founder-Karte (Felipe-Foto, LinkedIn-URL, Bio)
  - Impressum/Datenschutz/AGB
- **Visualisierungen noch SVG-Platzhalter**:
  - USP-Stepper-Szenen (pro Standard eine große SVG) — ersetzen durch Screenshots / Persona-Bilder
  - Cap-Demo-Thumbs (Icons auf farbigem Background) — ersetzen durch Persona-Rollen-Shots (siehe `persona.md`)
- **Nicht angefasst**: Cockpit-Iframe im Hero (noch Pocket-CEO-Demo)
- **Deploy**: Noch nicht. Vercel-Setup macht Felipe selbst, wenn Brand-Assets + Legal ready.

## Sales Motion — später entscheiden

Wenn Felipe sich entschieden hat, forken wir eines (oder beide):

| Motion | Source | Aufwand | Timing |
|--------|--------|---------|--------|
| **LinkedIn** | `tools/job-pipeline/` (Ruby-Konzept → Felipe's Agent) | Mittel (Branding + Geo + Agent-Name) | Nach Brand + Pilot-Niche |
| **Cold Email** | `tools/cold-email-pipeline/` + `/niche-research` skill | Niedrig (skills sind generic) | Nach Brand + Pilot-Niche |

## Recent Wins

- **2026-04-21** — Workspace angelegt, LP geforkt + Positioning auf "digitale Mitarbeiter" umgeschrieben. Basis fürs Review mit Felipe steht.
- **2026-04-21** — Build + Demos zusammengeführt; USP zu Click-through-Stepper umgebaut.
- **2026-04-21** — Brand auf **DMA** festgelegt; 6. Rolle **Spezialist** (Custom-Sonderfälle) hinzugefügt; Persona-Dokument (`persona.md`) als Grundlage für Bild- und Animations-Produktion angelegt.

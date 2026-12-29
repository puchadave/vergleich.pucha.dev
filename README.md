# PUCHA|DEV Vergleich

Eigenständige, responsive Vergleichs- und Entscheidungshilfe unter https://vergleich.pucha.dev.

## Umfang

- Internet / DSL
- Mobilfunk
- Strom
- Gas
- Paketversand
- Mietwagen
- Vergleichsmethodik und redaktioneller Ratgeber
- Browser-lokaler Rechner zum Gegenüberstellen von bis zu drei selbst eingegebenen Angeboten

## Transparenz und Funktionsgrenzen

Die Website ist eine redaktionelle Vergleichshilfe, keine Live-Tarifdatenbank. Sie ruft keine aktuellen Anbieterpreise ab, behauptet keine vollständige Marktübersicht, erzeugt keine Anbieter-Rankings und vermittelt keine Verträge. Der Rechner verarbeitet die Eingaben ausschließlich im Browser; es gibt keine Übermittlung an einen Rechnerdienst und keine Speicherung durch die Website.

Es sind keine Affiliate-Widgets, Affiliate-IDs, Tracking-Skripte, Analyse-Dienste, Werbepixel oder externen Schriftbibliotheken integriert. Partnerprogramme dürfen nur nach eigenständiger Prüfung ihrer Teilnahmebedingungen, Zulässigkeit, Einwilligungsanforderungen und Offenlegung integriert werden.

## Deployment

- GitHub Pages Workflow: `.github/workflows/pages.yml` (GitHub Actions)
- Default Branch: `main`
- Repository-Datei `CNAME`: enthält `vergleich.pucha.dev` als dokumentierten Domainwert; bei einem Custom-Actions-Workflow wird diese Datei laut GitHub nicht zur Domainkonfiguration verwendet.
- GitHub-Konfiguration: Repository → Settings → Pages → Custom domain → `vergleich.pucha.dev` speichern.
- deSEC-DNS: CNAME-Record, Name `vergleich`, Ziel `puchadave.github.io.` (ohne Repository-Namen im Ziel).
- Anschließend DNS-Auflösung und HTTPS-Status in GitHub Pages prüfen. HTTPS erst aktivieren, wenn GitHub das Zertifikat bereitstellt.

## Vor öffentlichem Produktivbetrieb zwingend

1. Impressum: Platzhalter auf `impressum.html` anhand des tatsächlichen Betreibers und der ladungsfähigen Anbieteranschrift vollständig und rechtlich korrekt ersetzen.
2. Datenschutz: `datenschutz.html` anhand der realen Hosting-, Log-, Kontakt- und Dienstekonfiguration prüfen und vervollständigen.
3. DNS: CNAME bei deSEC prüfen; Custom Domain zusätzlich unter Repository Settings → Pages eintragen. Bei GitHub Actions reicht die CNAME-Datei im Repository allein nicht aus.
4. Deployment: letzten GitHub Actions Pages-Lauf auf `success` prüfen.
5. Live-Prüfung: Domain, TLS, Canonicals, Sitemap, Mobilansicht, Links und Browser-Konsole testen.

Die Impressumsangaben enthalten bis zur Bestätigung des Betreibermodells bewusst Platzhalter. Die Datenschutzhinweise beschreiben den aktuell implementierten statischen Rechner und müssen mit der tatsächlichen Hosting- und Betreiberkonfiguration abgeglichen werden. Die Website ist technisch vorbereitet, aber rechtlich nicht veröffentlichungsfertig, solange die Impressumsangaben offen sind.

## Design

PUCHA|DEV: Near-black `#0b0c0f`, Signal Red `#ff1b2d`, kontrastreiche Typografie, semantisches HTML, responsive Layouts und Reduced-Motion-Unterstützung.

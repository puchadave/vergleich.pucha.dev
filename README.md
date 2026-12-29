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

- GitHub Pages Workflow: `.github/workflows/pages.yml`
- Default Branch: `main`
- Custom Domain Datei: `CNAME` mit `vergleich.pucha.dev`
- DNS für GitHub Pages: CNAME Record `vergleich` auf `puchadave.github.io.`
- HTTPS erst aktivieren, wenn die Domain korrekt auf GitHub Pages zeigt und das Zertifikat bereitgestellt wurde.

## Vor öffentlichem Produktivbetrieb zwingend

1. Impressum: Platzhalter auf `impressum.html` anhand des tatsächlichen Betreibers und der ladungsfähigen Anbieteranschrift vollständig und rechtlich korrekt ersetzen.
2. Datenschutz: `datenschutz.html` anhand der realen Hosting-, Log-, Kontakt- und Dienstekonfiguration prüfen und vervollständigen.
3. DNS: CNAME bei deSEC prüfen und GitHub Pages Custom Domain / HTTPS Status verifizieren.
4. Deployment: letzten GitHub Actions Pages-Lauf auf `success` prüfen.
5. Live-Prüfung: Domain, TLS, Canonicals, Sitemap, Mobilansicht, Links und Browser-Konsole testen.

Die Impressum- und Datenschutzhinweise enthalten bis zur Bestätigung des Betreibermodells bewusst Platzhalter. Die Website ist technisch vorbereitet, aber rechtlich nicht veröffentlichungsfertig, solange diese Angaben offen sind.

## Design

PUCHA|DEV: Near-black `#0b0c0f`, Signal Red `#ff1b2d`, kontrastreiche Typografie, semantisches HTML, responsive Layouts und Reduced-Motion-Unterstützung.

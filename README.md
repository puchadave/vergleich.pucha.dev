# PUCHA|DEV Vergleich

Eigenständige, responsive Vergleichs- und Entscheidungshilfe unter https://vergleich.pucha.dev.

## Umfang

Internet / DSL, Mobilfunk, Strom, Gas, Paketversand, Mietwagen, Vergleichsmethodik, Ratgeber und ein browser-lokaler Rechner zum Gegenüberstellen von bis zu drei selbst eingegebenen Angeboten.

## Offizielle Markenassets

Die Website verwendet die offizielle Vergleichsmarke aus `puchadave/assets/assets/img/puchadev/vergleich/`:
- `logo_quer.png` als primäres Kopfzeilenlogo
- `logo_schrift.png` als ergänzendes Footer-Logo
- `banner.jpeg` als Hauptbanner
- `banner-kontakt-v2.jpeg` als Kontaktbanner
- `pucha-dev-mark.svg` als Favicon

Beim GitHub-Pages-Build werden die Dateien aus dem öffentlichen `puchadave/assets`-Repository geholt, lokal in optimierte WebP-Dateien umgewandelt und in die statische Website eingebaut. Zur Laufzeit werden keine externen Bildserver kontaktiert. Das Hauptbanner bleibt zusätzlich als JPEG für Open-Graph-Vorschaubilder verfügbar.

## Transparenz und Funktionsgrenzen

Redaktionelle Vergleichshilfe, keine Live-Tarifdatenbank. Keine vollständige Anbieterabdeckung, keine automatischen Anbieterrankings, keine Buchungsfunktion und keine Vertragsvermittlung. Der Rechner verarbeitet die Eingaben ausschließlich lokal im Browser. Es sind keine Affiliate-Widgets, Affiliate-IDs, Tracking-Skripte, Analyse-Dienste oder Werbepixel eingebunden.

## Deployment

- GitHub Pages Workflow: `.github/workflows/pages.yml`
- Default Branch: `main`
- Custom Domain: `vergleich.pucha.dev`
- deSEC: CNAME `vergleich` → `puchadave.github.io.`
- GitHub: Repository → Settings → Pages → Custom domain → `vergleich.pucha.dev`

## Vor öffentlichem Betrieb

Impressumsangaben und Datenschutzhinweise müssen anhand des tatsächlichen Betreibers, Hosting-Setups und Geschäftsmodells geprüft werden. Keine Live-Preise oder Vermittlungsfunktionen behaupten, solange diese technisch und rechtlich nicht umgesetzt sind.

## Design

PUCHA|DEV: Near-black `#0b0c0f`, Signal Red `#ff1b2d`, responsive semantische HTML-Struktur und Reduced-Motion-Unterstützung.

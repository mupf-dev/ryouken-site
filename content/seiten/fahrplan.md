title: Fahrplan
summary: Wie sich Ryōken Schritt für Schritt entwickelt – vom Azure-Inventar über Identitäten und Regeln bis zu Angriffspfaden, Scans und weiteren Anbietern.
toc: ja
---
## Grundsatz

Ryōken entsteht in **kleinen, lauffähigen Schritten**. Jeder Schritt endet mit einer nutzbaren Version, die
im eigenen Betrieb getestet wird. Die Reihenfolge folgt dem Mehrwert: erst das Inventar, dann Identitäten und
Regeln, dann die Verknüpfung zu Angriffspfaden. Termine nennen wir bewusst nicht.

| Schritt | Inhalt | Stand |
|---|---|---|
| 1 | Azure-Inventar, sichere Anmeldung, Inventar-Oberfläche | erledigt (Version 0.1, Dezember 2026) |
| 2 | Entra-ID-Identitäten, Kernregeln, Befunde | als Nächstes |
| 3 | Graph-Kern, gefährliche Kombinationen, Angriffspfade | geplant |
| 4 | Agentloser Scan (Snapshot → SBOM → OSV/NVD) | geplant |
| 5 | Weitere Anbieter: Hetzner, Kubernetes, AWS, GCP | geplant |
| 6 | CIEM, IaC-Scan, Compliance-Berichte, MCP-Server | geplant |

## Schritt 1: Azure-Inventar (erledigt) {#schritt-1}

- Azure nur lesend über den Azure Resource Graph einlesen: Ressourcen, Ressourcengruppen, Subscriptions.
- Paging, Wiederholung bei Drosselung, Erkennung gelöschter Ressourcen.
- Inventar in Postgres, Web-Oberfläche mit Kennzahlen, Suche, Filtern, Tabelle und Detailansicht.
- Anmeldung mit Passwort (Argon2id) und TOTP-Pflicht, Sperre nach Fehlversuchen, strikte CSP.
- Betrieb als ein Container (distroless, ohne Root-Rechte) plus Postgres per Docker Compose.

## Schritt 2: Identitäten und Regeln (als Nächstes) {#schritt-2}

- Collector für Entra ID: Benutzer, Gruppen, Dienstprinzipale, verwaltete Identitäten, Rollenzuweisungen.
- Ressourcen und Identitäten als Knoten und Kanten im Graphen speichern.
- Regel-Engine mit rund 30 Kernregeln, angelehnt an die CIS-Benchmarks.
- Befunde in der Oberfläche, je Ressource und als Liste.

## Schritt 3: Angriffspfade {#schritt-3}

- Eigener Graph-Kern in Rust im Speicher; Postgres bleibt der dauerhafte Speicher für Knoten, Kanten und Verlauf.
- Graph-Abfragen für gefährliche Kombinationen, z. B. „aus dem Internet erreichbar“ + „Identität mit Schreibrechten“ + „sensible Daten“.
- Pfadsuche und Priorisierung nach dem Pfad statt nach dem Einzelbefund.
- Graph-Ansicht in der Oberfläche.

## Schritt 4: Agentloser Scan {#schritt-4}

- Snapshots von Datenträgern, daraus eine Software-Stückliste (SBOM), Abgleich mit OSV und NVD.
- Anfangs ein bewährter Scanner hinter einer austauschbaren Schnittstelle, langfristig eine eigene Umsetzung in Rust.
- Schwachstellen fließen als Befunde in den Graphen und verschärfen Angriffspfade.
- Die dafür nötigen Rechte (Snapshots anlegen) werden vor diesem Schritt eigens entschieden.

## Schritt 5: Weitere Anbieter {#schritt-5}

Hetzner Cloud und Kubernetes zuerst, danach AWS und GCP. Jeder Anbieter ist ein eigener Collector, der in dasselbe
Graph-Modell schreibt – Regeln und Pfadsuche funktionieren dann anbieterübergreifend.

## Schritt 6: Breite der Plattform {#schritt-6}

- **CIEM:** effektive Rechte berechnen, ungenutzte und überzählige Rechte finden.
- **IaC-Scan:** Terraform und andere Infrastruktur-Beschreibungen vor dem Ausrollen prüfen.
- **Compliance-Berichte:** BSI IT-Grundschutz und ISO 27001, abgeleitet aus Regeln und Graph.
- **MCP-Server:** Graph, Befunde und Pfade für KI-Assistenten abfragbar – nur lesend.

## Veröffentlichung des Quellcodes {#quellcode}

Der Quellcode wird unter der FSL-1.1-ALv2 veröffentlicht, sobald die Grundlagen stabil sind. Bis dahin
informiert diese Website über den Stand. Mehr zur Lizenz: [Mitmachen](mitmachen.html#lizenz).

title: Funktionen
summary: Was Ryōken in Version 0.1 kann – Azure-Inventar, Oberfläche, sichere Anmeldung – und welche Funktionen geplant sind.
toc: ja
---
## Überblick

Ryōken ist eine selbst gehostete Cloud-Sicherheitsplattform (CNAPP). Der Kern-Mehrwert ist der **Sicherheitsgraph**:
Ressourcen, Identitäten, Netz, Rechte und Daten werden als Knoten und Kanten verbunden. Daraus lassen sich
gefährliche Kombinationen und Angriffspfade ableiten und priorisieren – statt Hunderte Einzelbefunde gleichrangig aufzulisten.

Ryōken wächst in kleinen Schritten. Diese Seite trennt deshalb klar zwischen dem, was **heute vorhanden** ist
(Version 0.1, Dezember 2026), und dem, was **geplant** ist.

| Bereich | Stand |
|---|---|
| Azure-Ressourcen einlesen (Azure Resource Graph) | vorhanden |
| Inventar in Postgres, Erkennung gelöschter Ressourcen | vorhanden |
| Web-Oberfläche: Kennzahlen, Suche, Filter, Tabelle, Detailansicht | vorhanden |
| Anmeldung mit Passwort und TOTP-Pflicht | vorhanden |
| Betrieb als ein Container plus Postgres (Docker Compose) | vorhanden |
| Entra-ID-Identitäten und Rollenzuweisungen | geplant (nächster Schritt) |
| Regel-Engine mit Kernregeln (angelehnt an CIS) | geplant (nächster Schritt) |
| Graph-Kern, gefährliche Kombinationen, Angriffspfade | geplant |
| Agentloser Schwachstellen-Scan (Snapshot → SBOM → OSV/NVD) | geplant |
| Weitere Anbieter: Hetzner, Kubernetes, AWS, GCP | geplant |
| CIEM, IaC-Scan, Compliance-Berichte, MCP-Server | geplant |

## Vorhanden: Azure-Inventar {#azure}

Ryōken liest Azure-Umgebungen **ausschließlich lesend** über den Azure Resource Graph ein. Eine Abfrage liefert
Ressourcen, Ressourcengruppen und Subscriptions in einem Durchlauf, auch über mehrere Subscriptions hinweg.

- **Paging:** Große Umgebungen werden seitenweise abgefragt, bis alle Datensätze vorliegen.
- **Drosselung:** Bei Drosselung (HTTP 429) oder Serverfehlern wartet Ryōken die vom Dienst genannte Zeit ab und
  wiederholt die Anfrage, statt den Lauf abzubrechen.
- **Gelöschte Ressourcen:** Jeder Lauf merkt sich, welche Ressourcen er gesehen hat. Was in einer vollständig
  eingelesenen Subscription nicht mehr auftaucht, wird als gelöscht markiert – innerhalb einer Datenbank-Transaktion,
  damit ein abgebrochener Lauf nichts falsch markiert.
- **Anmeldung an Azure:** über einen Dienstprinzipal mit Leserolle oder ein kurzlebiges Zugriffstoken.
  Ryōken braucht keine Schreibrechte.

## Vorhanden: Inventar-Oberfläche {#oberflaeche}

Die Web-Oberfläche (Svelte) ist in das Programm eingebettet und wird vom Rust-Server ausgeliefert – ohne eigenen
Node-Dienst im Betrieb.

- **Kennzahlen:** Anzahl der Ressourcen gesamt, je Ressourcentyp und je Subscription (mit Anzeigenamen).
- **Suche und Filter:** Suche in Namen und Ressourcen-IDs, Filter nach Ressourcentyp und Subscription.
- **Tabelle:** Name, Typ, Ressourcengruppe, Region und Subscription, seitenweise blätterbar.
- **Detailansicht:** Typ, Ressourcen-ID, Subscription, Region, erste und letzte Sichtung, Tags und alle Eigenschaften, wie Azure sie liefert.

## Vorhanden: Anmeldung und Härtung {#anmeldung}

Eine Sicherheitsplattform enthält eine Landkarte der eigenen Angriffsfläche. Ryōken schützt den Zugang deshalb von
Anfang an streng:

- **Passwort** als Argon2id-Hash, **zweiter Faktor (TOTP) ist Pflicht** – es gibt keine Anmeldung ohne.
- **Schutz vor Code-Wiederverwendung:** Ein einmal verwendeter TOTP-Code wird kein zweites Mal angenommen.
- **Sperre nach Fehlversuchen:** Nach mehreren Fehlversuchen wird die Anmeldung für das Konto vorübergehend gesperrt.
- **Sitzungen:** zufällige Sitzungsschlüssel, nur als Hash gespeichert, Cookie mit `HttpOnly`, `Secure` und `SameSite=Strict`, begrenzte Laufzeit.
- **Strikte Content-Security-Policy** ohne Inline-Skripte, dazu `X-Frame-Options`, HSTS und `Referrer-Policy`.
- Benutzer werden auf der Kommandozeile angelegt; der TOTP-Schlüssel wird dabei einmalig angezeigt.

## Geplant: Identitäten aus Entra ID {#identitaeten}

Ein Collector für Entra ID bringt Benutzer, Gruppen, Dienstprinzipale, verwaltete Identitäten und
Rollenzuweisungen in den Graphen. Erst damit wird sichtbar, *wer* oder *was* auf eine Ressource zugreifen kann –
die Grundlage für Angriffspfade.

## Geplant: Sicherheitsgraph und Angriffspfade {#graph}

Ein eigener Graph-Kern in Rust hält den Graphen im Speicher und sucht Pfade: von aus dem Internet erreichbaren
Einstiegspunkten über Identitäten und Rechte bis zu sensiblen Daten. Befunde, die einzeln „mittel“ wären, werden
so als zusammenhängendes Risiko erkennbar und nach dem Pfad priorisiert. Dauerhaft gespeichert werden Knoten,
Kanten und Verlauf in Postgres. Die Oberfläche erhält eine Graph-Ansicht.

## Geplant: Regel-Engine {#regeln}

Kernregeln, angelehnt an die CIS-Benchmarks, prüfen Konfigurationen der Knoten (z. B. öffentlich erreichbare
Verwaltungsports, fehlende Verschlüsselung, zu weite Rollen). Regeln liefern Befunde, die der Graph zu Pfaden verbindet.

## Geplant: agentloser Scan {#scan}

Ohne Agenten auf den Maschinen: Ryōken erstellt Snapshots von Datenträgern, leitet daraus eine Software-Stückliste
(SBOM) ab und gleicht sie mit Schwachstellen-Datenbanken (OSV, NVD) ab. Anfangs übernimmt das ein bewährter Scanner
hinter einer austauschbaren Schnittstelle, später eine eigene Umsetzung. Ob und wie Snapshots angelegt werden,
wird vor diesem Schritt eigens entschieden – bis dahin genügen Leserechte.

## Geplant: weitere Bereiche {#weitere}

- **Weitere Anbieter:** Hetzner Cloud, Kubernetes, AWS, GCP.
- **CIEM:** effektive Rechte von Identitäten auswerten und überzählige Rechte finden.
- **IaC-Scan:** Infrastruktur-Code vor dem Ausrollen prüfen.
- **Compliance-Berichte:** BSI IT-Grundschutz und ISO 27001.
- **MCP-Server:** Graph und Befunde für KI-Assistenten abfragbar machen – nur lesend, mit denselben Rechten wie in der Oberfläche.

Reihenfolge und Stand: [Fahrplan](fahrplan.html).

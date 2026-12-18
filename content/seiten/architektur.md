title: Architektur
summary: Aufbau von Ryōken – Rust-Crates, Postgres plus Graph im Speicher, Datenfluss vom Collector über Graph und Regeln zu Oberfläche, API und MCP; nur Leserechte, Zugangsdaten nur am Betriebsort.
toc: ja
---
## Überblick

Ryōken ist ein einzelnes Rust-Programm mit eingebetteter Web-Oberfläche, das neben einer Postgres-Datenbank läuft.
Der Datenfluss ist immer derselbe: **Collector → Speicher → Graph → Regeln → Oberfläche, API und MCP.**
Version 0.1 enthält den ersten Collector, den Speicher und die Oberfläche; Graph-Kern und Regeln sind die nächsten Bausteine.

::: html
<figure class="diagram">
<svg viewBox="0 0 760 300" role="img" aria-labelledby="arch-t arch-d">
  <title id="arch-t">Datenfluss in Ryōken</title>
  <desc id="arch-d">Links die Collectors: Azure über den Azure Resource Graph ist vorhanden, Entra ID und weitere Anbieter sind geplant. Sie schreiben in Postgres, das Inventar, Knoten, Kanten und Verlauf dauerhaft speichert. Daraus lädt der geplante Graph-Kern den Graphen in den Speicher; die geplante Regel-Engine markiert Befunde, die der Graph-Kern zu Angriffspfaden verbindet. Rechts die Ausgaben: Web-Oberfläche und API sind vorhanden, ein MCP-Server ist geplant. Durchgezogene Rahmen bedeuten vorhanden, gestrichelte geplant.</desc>
  <defs><marker id="ar-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path class="arrowhead" d="M0,0 L10,5 L0,10 z"/></marker></defs>
  <text class="s" x="10" y="18">Collectors · nur lesend</text>
  <rect class="box2" x="10" y="30" width="160" height="50"/><text class="b" x="22" y="52">Azure</text><text class="s" x="22" y="69">Resource Graph</text>
  <rect class="box3 dash" x="10" y="100" width="160" height="50"/><text class="b" x="22" y="122">Entra ID</text><text class="s" x="22" y="139">Identitäten, Rollen</text>
  <rect class="box3 dash" x="10" y="170" width="160" height="50"/><text class="b" x="22" y="192">Weitere Anbieter</text><text class="s" x="22" y="209">Hetzner, K8s, AWS, GCP</text>
  <path class="ln" d="M170 55 C188 55 186 115 206 115M170 125 H206M170 195 C188 195 186 135 206 135" marker-end="url(#ar-ah)"/>
  <rect class="box2" x="208" y="95" width="140" height="60"/><text class="b" x="220" y="118">Postgres</text><text class="s" x="220" y="135">Inventar, Knoten,</text><text class="s" x="220" y="148">Kanten, Verlauf</text>
  <path class="ln" d="M348 112 C366 112 364 68 386 68M348 138 C366 138 364 178 386 178" marker-end="url(#ar-ah)"/>
  <rect class="box3 dash" x="388" y="40" width="150" height="56"/><text class="b" x="400" y="63">Graph-Kern</text><text class="s" x="400" y="80">im Speicher, Pfadsuche</text>
  <rect class="box3 dash" x="388" y="150" width="150" height="56"/><text class="b" x="400" y="173">Regel-Engine</text><text class="s" x="400" y="190">Befunde (CIS-angelehnt)</text>
  <path class="ln" d="M463 150 V100" marker-end="url(#ar-ah)"/>
  <path class="ln" d="M538 68 C566 68 566 55 596 55M538 68 C566 68 566 125 596 125M538 178 C566 178 566 195 596 195" marker-end="url(#ar-ah)"/>
  <text class="s" x="598" y="18">Ausgaben · mit Anmeldung</text>
  <rect class="box2" x="598" y="30" width="152" height="50"/><text class="b" x="610" y="52">Web-Oberfläche</text><text class="s" x="610" y="69">Svelte, eingebettet</text>
  <rect class="box2" x="598" y="100" width="152" height="50"/><text class="b" x="610" y="122">API</text><text class="s" x="610" y="139">JSON, Sitzung</text>
  <rect class="box3 dash" x="598" y="170" width="152" height="50"/><text class="b" x="610" y="192">MCP-Server</text><text class="s" x="610" y="209">für KI-Assistenten</text>
  <rect class="box2" x="10" y="256" width="26" height="18"/><text class="s" x="44" y="270">vorhanden (Version 0.1)</text>
  <rect class="box3 dash" x="210" y="256" width="26" height="18"/><text class="s" x="244" y="270">geplant</text>
</svg>
<figcaption>Datenfluss: Collector → Speicher → Graph → Regeln → Oberfläche, API und MCP.</figcaption>
</figure>
:::

## Grundsätze {#grundsaetze}

- **Nur Leserechte in der Cloud.** Collectors lesen Konfigurationen und Metadaten; Ryōken ändert in den
  überwachten Umgebungen nichts. Für Azure genügt eine Leserolle.
- **Zugangsdaten nur am Betriebsort.** Zugangsdaten für die Cloud-Anbieter werden der laufenden Instanz als
  Umgebungsvariablen übergeben – sie liegen weder in der Datenbank noch im Quellcode oder Image.
- **Selbst gehostet.** Inventar, Graph und Befunde bleiben in der eigenen Umgebung; es gibt keinen Cloud-Dienst
  des Herstellers, an den Daten fließen.
- **Eigenentwicklung im Kern.** Graph, Priorisierung, Oberfläche, API und MCP entstehen selbst in Rust. Externe
  Werkzeuge (etwa ein Schwachstellen-Scanner) sitzen nur hinter austauschbaren Schnittstellen.
- **Ein Programm, ein Container.** Server, Oberfläche und Kommandozeile stecken in einem Binary.

## Rust-Crates {#crates}

Der Code ist ein Cargo-Workspace. Jede Aufgabe hat ein eigenes Crate:

| Crate | Aufgabe | Stand |
|---|---|---|
| `ryouken-model` | gemeinsames Datenmodell: Ressourcen, später Knoten, Kanten, Befunde | vorhanden |
| `ryouken-store` | Postgres-Zugriff, Migrationen, Inventar, Sitzungen, Benutzer | vorhanden |
| `ryouken-collect-azure` | Azure nur lesend über den Azure Resource Graph | vorhanden |
| `ryouken-server` | HTTP-Server, API, Anmeldung, Auslieferung der Oberfläche, Kommandozeile; später MCP | vorhanden |
| `ryouken-graph` | Graph-Kern im Speicher, Pfadsuche | geplant |
| `ryouken-rules` | Regel-Engine und Kernregeln | geplant |
| `ryouken-scan` | Scanner-Schnittstelle für den agentlosen Scan | geplant |

Die Web-Oberfläche liegt als Svelte-Projekt daneben. Sie wird beim Bauen zu statischen Dateien übersetzt und
in das Binary eingebettet – im Betrieb läuft kein Node-Dienst.

## Speicher: Postgres plus Graph im Speicher {#speicher}

Ryōken trennt **dauerhaftes Speichern** und **schnelles Durchsuchen**:

- **Postgres** ist die einzige dauerhafte Quelle: heute das Inventar mit erster und letzter Sichtung jeder
  Ressource sowie die Läufe der Collectors, künftig auch Knoten, Kanten und deren Verlauf.
- **Graph-Kern im Speicher** (geplant): Für die Pfadsuche lädt Ryōken den Graphen in eigene Rust-Datenstrukturen.
  Abfragen wie „von außen erreichbar → Identität mit Schreibrechten → sensible Daten“ laufen dort, ohne die
  Datenbank bei jedem Schritt zu befragen.

Eine eigene Graph-Datenbank ist bewusst nicht vorgesehen. Postgres ist bekannt, leicht zu sichern und reicht als
dauerhafter Speicher; die Graph-Logik bleibt im Rust-Kern.

## Ablauf eines Collector-Laufs {#lauf}

1. Der Collector meldet sich mit den Zugangsdaten aus der Umgebung beim Anbieter an.
2. Er fragt alle Ressourcen, Ressourcengruppen und Subscriptions seitenweise ab und wiederholt gedrosselte Anfragen.
3. Die Ergebnisse werden in einer Transaktion gespeichert: neue Ressourcen angelegt, bekannte aktualisiert,
   nicht mehr gesehene als gelöscht markiert – nur in Subscriptions, die vollständig gelesen wurden.
4. Der Lauf wird mit Zeitpunkt und Zählern protokolliert; die Oberfläche zeigt den letzten Lauf.

## Betrieb {#betrieb}

- **Container:** mehrstufig gebaut, Laufzeit-Image ohne Shell (distroless), Ausführung ohne Root-Rechte,
  eingebaute Zustandsprüfung.
- **Docker Compose:** Ryōken und Postgres; davor ein Reverse-Proxy mit TLS.
- **Kommandozeile:** Benutzer anlegen oder zurücksetzen (mit einmaliger Anzeige des TOTP-Schlüssels),
  Collector-Lauf starten, Zustand prüfen.
- **Härtung des Webservers:** strikte Content-Security-Policy, HSTS, Schutz gegen Einbetten in fremde Seiten,
  keine Zwischenspeicherung von API-Antworten.

Mehr zum Sicherheitsmodell: [Dokumentation](doku/sicherheitsmodell.html).

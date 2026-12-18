title: Der Sicherheitsgraph
summary: Begriffe und Idee hinter Ryōken – Knoten, Kanten, Befunde, gefährliche Kombinationen und Angriffspfade.
group: konzept
order: 10
quelle: Projektbeschreibung und Entscheidungen
---
## Warum ein Graph?

Cloud-Umgebungen bestehen aus vielen kleinen Bausteinen: virtuelle Maschinen, Netze, Speicherkonten, Datenbanken,
Identitäten, Rollen. Sicherheitsprobleme entstehen selten in einem einzelnen Baustein, sondern in der
**Verbindung** mehrerer: Ein offener Port ist nur dann dringend, wenn dahinter eine Maschine sitzt, deren Identität
etwas Wertvolles erreichen kann.

Listen von Einzelbefunden bilden diese Verbindungen nicht ab. Ein Graph schon: Jeder Baustein ist ein Knoten, jede
Beziehung eine Kante. Fragen wie „Was ist von außen erreichbar und kann auf Kundendaten schreiben?“ werden damit zu
Pfadabfragen.

## Begriffe

| Begriff | Bedeutung |
|---|---|
| Knoten | ein Baustein der Umgebung: Ressource, Identität, Netz, Rolle, Datenspeicher |
| Kante | eine Beziehung: „erreichbar von“, „hat Rolle auf“, „ist Mitglied von“, „liest/schreibt“ |
| Befund | eine Schwäche an einem Knoten, festgestellt durch eine Regel oder einen Scan |
| Gefährliche Kombination | mehrere Befunde und Kanten, die zusammen ein deutlich höheres Risiko ergeben |
| Angriffspfad | eine Kette von Kanten von einem Einstiegspunkt (z. B. Internet) bis zu einem wertvollen Ziel |
| Priorität | Dringlichkeit, abgeleitet aus dem Pfad – nicht nur aus dem Einzelbefund |

## Ein Beispiel

1. Eine virtuelle Maschine hat eine öffentliche Adresse, eine Netzwerkregel erlaubt den Verwaltungsport aus dem Internet.
2. Der Maschine ist eine verwaltete Identität zugeordnet.
3. Diese Identität hat die Rolle „Mitwirkender“ auf einem Speicherkonto.
4. Das Speicherkonto enthält Kundendaten.

Jede dieser Tatsachen allein ergibt höchstens einen mittleren Befund. Als Pfad gelesen ergibt sich: Wer die Maschine
übernimmt, kann Kundendaten lesen und verändern. Ryōken soll genau diesen Pfad als **einen** kritischen Eintrag
zeigen – mit allen beteiligten Knoten, damit klar ist, wo man ihn am günstigsten unterbricht.

## Was Version 0.1 davon enthält

Version 0.1 legt das Fundament: Ressourcen aus Azure werden vollständig und aktuell eingelesen und gespeichert.
Identitäten, Kanten, Regeln und die Pfadsuche folgen in den nächsten Schritten, siehe [Fahrplan](../fahrplan.html).

## Woher die Daten kommen

- **Collectors** lesen Anbieter-Schnittstellen nur lesend aus – zuerst Azure, danach Entra ID, Hetzner Cloud,
  Kubernetes, AWS und GCP.
- **Regeln** werten Konfigurationen aus, angelehnt an die CIS-Benchmarks.
- **Scans** (geplant) ergänzen Schwachstellen in installierter Software, ohne Agenten auf den Maschinen.

Alle Quellen schreiben in dasselbe Modell. Deshalb funktionieren Regeln und Pfadsuche später auch über
Anbietergrenzen hinweg – etwa von einem Kubernetes-Cluster zu einer Datenbank in einer anderen Cloud.

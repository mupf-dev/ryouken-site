title: Sicherheitsmodell und Betrieb
summary: Wie Ryōken sich selbst schützt – Leserechte, Umgang mit Zugangsdaten, Anmeldung mit TOTP-Pflicht, Härtung des Webservers und Betrieb als Container.
group: betrieb
order: 10
quelle: Projektbeschreibung und Entscheidungen
---
## Warum Ryōken selbst gut geschützt sein muss

Eine Cloud-Sicherheitsplattform enthält eine vollständige Landkarte der eigenen Umgebung – und später auch ihre
Schwachstellen und Angriffspfade. Für Angreifer ist das eine wertvolle Vorlage. Ryōken ist deshalb von Anfang an
auf einen kleinen, gut geschützten Zugang ausgelegt.

## Leserechte statt Schreibrechte

- Collectors brauchen in der Cloud **nur Leserechte**. Für Azure genügt eine Leserolle auf den gewünschten Subscriptions.
- Ryōken ändert in den überwachten Umgebungen nichts. Behebungen bleiben bei den Verantwortlichen und ihren
  gewohnten Werkzeugen.
- Für den geplanten agentlosen Scan werden zusätzliche Rechte (Snapshots) nötig. Darüber wird vor diesem
  Schritt eigens entschieden; bis dahin bleibt es bei Leserechten.

## Zugangsdaten

- Zugangsdaten für die Anbieter werden der Instanz **als Umgebungsvariablen am Betriebsort** übergeben – etwa die
  Daten eines Dienstprinzipals oder ein kurzlebiges Zugriffstoken.
- Sie werden weder in der Datenbank gespeichert noch in das Container-Image oder den Quellcode übernommen.

## Anmeldung

- **Passwort** wird mit Argon2id gehasht gespeichert.
- **Zweiter Faktor ist Pflicht:** zeitbasierte Einmalcodes (TOTP) nach RFC 6238, kompatibel mit gängigen
  Authenticator-Apps. Der Schlüssel wird beim Anlegen eines Benutzers einmalig angezeigt.
- **Kein zweites Mal:** Ein bereits verwendeter Code wird abgelehnt, auch innerhalb seines Gültigkeitsfensters.
- **Sperre nach Fehlversuchen:** Nach wiederholten Fehlversuchen wird die Anmeldung für das Konto zeitweise gesperrt.
- **Keine Hinweise für Angreifer:** Auch bei unbekannter E-Mail-Adresse wird ein Passwort-Hash geprüft, damit die
  Antwortzeit nichts verrät.
- **Sitzungen:** zufällige Schlüssel, in der Datenbank nur als Hash; Cookie mit `HttpOnly`, `Secure` und
  `SameSite=Strict`, begrenzte Laufzeit, Abmelden löscht die Sitzung serverseitig.
- Benutzer werden auf der Kommandozeile der Instanz angelegt – es gibt keine offene Registrierung.

## Härtung des Webservers

| Maßnahme | Zweck |
|---|---|
| Content-Security-Policy nur mit eigenen Quellen, ohne Inline-Skripte | erschwert Cross-Site-Scripting |
| Einbetten in fremde Seiten verboten | verhindert Clickjacking |
| HSTS | erzwingt verschlüsselte Verbindungen |
| `Referrer-Policy: no-referrer`, `X-Content-Type-Options: nosniff` | keine Weitergabe von Adressen, kein Typ-Raten |
| API-Antworten nicht zwischenspeichern | keine Inventardaten in Zwischenspeichern |

## Betrieb

- **Ein Container** für Server, Oberfläche und Kommandozeile, gebaut auf einem minimalen Laufzeit-Image ohne Shell
  (distroless), ausgeführt ohne Root-Rechte, mit eingebauter Zustandsprüfung.
- **Postgres** als Datenbank, gemeinsam per Docker Compose betrieben.
- **Reverse-Proxy** mit TLS davor; die Instanz selbst muss nicht öffentlich erreichbar sein.
- **Datensicherung:** Es genügt, die Postgres-Datenbank zu sichern; der künftige Graph im Speicher wird daraus neu aufgebaut.

## Sicherheitslücken melden

Bitte vertraulich, wie auf der Seite [Mitmachen](../mitmachen.html#sicherheit) beschrieben.

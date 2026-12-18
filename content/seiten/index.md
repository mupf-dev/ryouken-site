title: Start
summary: Ryōken (猟犬, „Spürhund“) – selbst gehostete Cloud-Sicherheitsplattform in Rust. Ein Sicherheitsgraph aus Ressourcen, Identitäten, Netz, Rechten und Daten zeigt gefährliche Kombinationen und Angriffspfade statt langer Befundlisten.
hero: ja
---
::: html
<section class="hero" aria-labelledby="hero-titel">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Source-available · Rust · FSL-1.1-ALv2 · Version 0.1</p>
      <h1 id="hero-titel">Nicht tausend Befunde.<br><span class="hl">Die drei Pfade, die zählen.</span></h1>
      <p class="lead"><strong>Ryōken</strong> (猟犬, „Spürhund“) ist eine selbst gehostete Cloud-Sicherheitsplattform (CNAPP) in Rust. Sie liest Cloud-Umgebungen nur lesend ein und baut daraus einen <strong>Sicherheitsgraphen</strong> aus Ressourcen, Identitäten, Netz, Rechten und Daten. Ziel: gefährliche Kombinationen und Angriffspfade finden und priorisieren – statt einzelne Fehlkonfigurationen aufzulisten.</p>
      <div class="buttons">
        <a class="btn primary" href="funktionen.html">Was Ryōken kann</a>
        <a class="btn" href="architektur.html">Architektur</a>
        <a class="btn" href="fahrplan.html">Fahrplan</a>
      </div>
      <ol class="flow" aria-label="Arbeitsweise in Kurzform">
        <li><b>Cloud</b></li><li>nur lesend einlesen</li><li>Graph</li><li>Regeln</li><li><b>Angriffspfade</b></li>
      </ol>
    </div>
    <div class="hero-art">
      <svg class="art" viewBox="0 0 520 400" role="img" aria-labelledby="art-t art-d">
        <title id="art-t">Ein Angriffspfad im Sicherheitsgraphen</title>
        <desc id="art-d">Beispielgraph mit sieben Knoten. Hervorgehoben ist ein Pfad: aus dem Internet erreichbar ist eine virtuelle Maschine mit offenem Verwaltungsport; ihre Identität hat Schreibrechte auf ein Speicherkonto mit Kundendaten. Einzeln wären das drei mittlere Befunde, zusammen ergeben sie einen kritischen Angriffspfad. Daneben weitere Knoten ohne Befund: Subnetz, Admin-Gruppe, Schlüsseltresor und Netzwerkregel.</desc>
        <circle class="ring" cx="451" cy="336" r="58" style="transform-origin: 451px 336px"/>
        <!-- Kontext-Kanten -->
        <path class="wire" d="M260 156 C290 156 300 66 330 66"/>
        <path class="wire" d="M390 246 C410 246 420 166 440 166"/>
        <path class="wire" d="M130 170 C100 170 100 296 120 312"/>
        <path class="wire" d="M66 88 C66 230 24 230 24 250"/>
        <!-- Angriffspfad -->
        <path class="wire" d="M66 88 C66 156 100 156 130 156"/><path class="wire" d="M195 182 C195 246 230 246 260 246"/><path class="wire" d="M325 272 C325 336 360 336 390 336"/>
        <path class="pulse" d="M66 88 C66 156 100 156 130 156"/><path class="pulse p2" d="M195 182 C195 246 230 246 260 246"/><path class="pulse p3" d="M325 272 C325 336 360 336 390 336"/>
        <!-- Kontext-Knoten -->
        <rect class="dev-2" x="330" y="44" width="120" height="44" rx="5"/><text x="342" y="71">Subnetz · app</text>
        <rect class="dev-2" x="440" y="146" width="74" height="40" rx="5"/><text x="450" y="171">Admins</text>
        <rect class="dev-2" x="40" y="300" width="128" height="40" rx="5"/><text x="52" y="325">Schlüsseltresor</text>
        <rect class="dev-2" x="6" y="250" width="100" height="36" rx="5"/><text x="18" y="273">NSG-Regel</text>
        <!-- Pfad-Knoten -->
        <rect class="dev" x="10" y="40" width="112" height="48" rx="6"/><text class="t-strong" x="22" y="61">Internet</text><text x="22" y="78">öffentlich</text>
        <g class="float">
          <rect class="cloud" x="130" y="130" width="130" height="52" rx="6"/><text class="t-strong" x="142" y="152">VM · web-01</text><text x="142" y="170">Port 22 offen</text>
          <rect class="cloud" x="260" y="220" width="130" height="52" rx="6"/><text class="t-strong" x="272" y="242">Identität</text><text x="272" y="260">Mitwirkender</text>
        </g>
        <rect class="cloud" x="390" y="310" width="122" height="52" rx="6"/><text class="t-strong" x="402" y="332">Speicherkonto</text><text x="402" y="350">Kundendaten</text>
        <circle class="led" cx="500" cy="322" r="4"/>
        <rect class="dev" x="350" y="372" width="162" height="24" rx="4"/><text x="360" y="388">Angriffspfad · kritisch</text>
      </svg>
    </div>
  </div>
</section>

<div class="wrap stats-band">
  <ul class="stats" aria-label="Eckdaten">
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="6" cy="6" r="2"/><circle cx="18" cy="8" r="2"/><circle cx="9" cy="18" r="2"/><path d="M8 6.5l8 1.2M7 8l1.6 8M16.6 9.6l-6 7"/></svg></span><div><b>1 Graph</b><span>Ressourcen, Identitäten, Netz, Rechte und Daten in einem Modell</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg></span><div><b>Nur lesend</b><span>Leserechte in der Cloud genügen; Ryōken ändert dort nichts</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="4" y="6" width="16" height="12" rx="1"/><path d="M8 6V3M12 6V3M16 6V3M8 21v-3M12 21v-3M16 21v-3"/></svg></span><div><b>Rust</b><span>ein Container plus Postgres, Oberfläche eingebettet</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg></span><div><b>Selbst gehostet</b><span>Inventar und Befunde bleiben in der eigenen Umgebung</span></div></li>
  </ul>
</div>

<section class="section" aria-labelledby="problem">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Das Problem</p>
      <h2 id="problem" class="h2-plain">Einzelbefunde sagen wenig. Kombinationen sagen alles.</h2>
      <p class="muted-lead">Klassische Prüfwerkzeuge liefern lange Listen: offener Port hier, zu weite Rolle dort, ein Speicherkonto ohne Verschlüsselung mit eigenem Schlüssel. Jeder Punkt für sich ist „mittel“ – und das Team ertrinkt in Hunderten davon.</p>
      <p class="muted-lead">Gefährlich wird es, wenn sich Befunde verketten: Eine aus dem Internet erreichbare VM, deren Identität Schreibrechte auf ein Speicherkonto mit Kundendaten hat, ist ein konkreter Angriffspfad. Genau diese Zusammenhänge stehen in keiner Liste.</p>
    </div>
    <div>
      <p class="eyebrow">Der Ansatz</p>
      <h2 class="h2-plain">Ein Sicherheitsgraph als gemeinsame Sprache.</h2>
      <ul class="checks">
        <li><strong>Knoten</strong> sind Ressourcen, Identitäten, Netze, Rollen und Datenspeicher.</li>
        <li><strong>Kanten</strong> beschreiben Erreichbarkeit, Rechte, Mitgliedschaften und Zugriffe.</li>
        <li><strong>Regeln</strong> markieren Schwachstellen und Fehlkonfigurationen an den Knoten.</li>
        <li><strong>Pfadsuche</strong> verbindet Befunde zu Angriffspfaden von außen bis zu wertvollen Daten.</li>
        <li><strong>Priorität</strong> ergibt sich aus dem Pfad, nicht aus dem Einzelbefund.</li>
      </ul>
      <p class="note">Der Graph-Kern ist in Arbeit, siehe <a href="fahrplan.html">Fahrplan</a>.</p>
    </div>
  </div>
</section>

<section class="section alt" aria-labelledby="funktionen-kurz">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Funktionen</p>
      <h2 id="funktionen-kurz">Was heute läuft – und was als Nächstes kommt.</h2>
      <p>Ryōken wächst in kleinen, lauffähigen Schritten. Version 0.1 liest Azure ein und zeigt das Inventar; der Sicherheitsgraph und die Regeln folgen.</p>
    </div>
    <ul class="features">
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M7 18a4 4 0 0 1-.6-8A6 6 0 0 1 18 9a4.5 4.5 0 0 1-.5 9z"/><path d="M12 11v6M9.5 14.5L12 17l2.5-2.5"/></svg></span><h3><span class="status-ok">vorhanden</span><br>Azure einlesen</h3><p>Ressourcen, Ressourcengruppen und Subscriptions über den Azure Resource Graph – nur lesend, mit Paging, Wiederholung bei Drosselung und Erkennung gelöschter Ressourcen.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="1"/><path d="M3 9h18M9 9v11"/></svg></span><h3><span class="status-ok">vorhanden</span><br>Inventar-Oberfläche</h3><p>Kennzahlen je Ressourcentyp und Subscription, Suche, Filter, Tabelle mit Blättern und Detailansicht mit allen Eigenschaften einer Ressource.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="10" rx="1"/><path d="M8 11V7a4 4 0 0 1 8 0v4M12 15v2"/></svg></span><h3><span class="status-ok">vorhanden</span><br>Sichere Anmeldung</h3><p>Passwort (Argon2id) und zweiter Faktor (TOTP) als Pflicht, Schutz vor Code-Wiederverwendung, Sperre nach Fehlversuchen, strikte Content-Security-Policy.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M16 4a3 3 0 0 1 0 6M18 14c2 .7 3 2.8 3 6"/></svg></span><h3><span class="status-plan">geplant</span><br>Identitäten</h3><p>Benutzer, Gruppen, Dienstprinzipale, verwaltete Identitäten und Rollenzuweisungen aus Entra ID als Knoten und Kanten im Graphen.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="5" cy="6" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="19" cy="18" r="2"/><path d="M6.5 7.5l4 3M13.5 13.5l4 3"/></svg></span><h3><span class="status-plan">geplant</span><br>Graph und Angriffspfade</h3><p>Eigener Graph-Kern in Rust im Speicher, Pfadsuche von außen erreichbaren Einstiegen bis zu sensiblen Daten, Priorisierung nach Pfad.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 4h10v16H9zM5 8h4M5 12h4M5 16h4"/></svg></span><h3><span class="status-plan">geplant</span><br>Regeln und Berichte</h3><p>Regel-Engine mit Kernregeln angelehnt an CIS-Benchmarks, später Compliance-Berichte nach BSI IT-Grundschutz und ISO 27001.</p></li>
    </ul>
    <p class="note">Ausführlich: <a href="funktionen.html">Funktionen</a> · <a href="architektur.html">Architektur</a> · <a href="doku/index.html">Dokumentation</a>.</p>
  </div>
</section>

<section class="section" aria-labelledby="ablauf">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Fahrplan</p>
      <h2 id="ablauf">In kleinen Schritten zur vollständigen Plattform.</h2>
      <p>Jeder Schritt ist für sich nutzbar. Die Reihenfolge folgt dem Mehrwert: erst sehen, was da ist, dann verstehen, wie es zusammenhängt.</p>
    </div>
    <ol class="steps">
      <li><h3>Azure-Inventar</h3><p><span class="status-ok">erledigt</span> Nur lesend einlesen, Inventar speichern, sichere Anmeldung und Oberfläche.</p></li>
      <li><h3>Identitäten und Regeln</h3><p><span class="status-run">als Nächstes</span> Entra ID in den Graphen, erste Kernregeln, Befunde in der Oberfläche.</p></li>
      <li><h3>Angriffspfade</h3><p><span class="status-plan">geplant</span> Graph-Kern mit Pfadsuche, gefährliche Kombinationen, Priorisierung.</p></li>
      <li><h3>Breiter werden</h3><p><span class="status-plan">geplant</span> Agentloser Scan, weitere Anbieter, CIEM, IaC-Scan, Compliance-Berichte, MCP-Server.</p></li>
    </ol>
    <p class="note">Details: <a href="fahrplan.html">Fahrplan</a>.</p>
  </div>
</section>

<section class="section cta" aria-labelledby="start-cta">
  <div class="wrap">
    <div>
      <p class="eyebrow">Mitmachen</p>
      <h2 id="start-cta">Früh dabei sein.</h2>
      <p>Ryōken steht am Anfang. Der Quellcode wird unter der FSL-1.1-ALv2 veröffentlicht, sobald der erste Graph-Schritt steht – jede Version wird nach zwei Jahren automatisch Apache 2.0. Rückmeldungen zu Anforderungen, Regeln und Anbietern sind schon jetzt willkommen.</p>
      <div class="buttons">
        <a class="btn primary" href="mitmachen.html">Mitmachen &amp; Kontakt</a>
        <a class="btn" href="mitmachen.html#lizenz">Zur Lizenz</a>
        <a class="btn" href="fahrplan.html">Fahrplan</a>
      </div>
    </div>
    <div class="status">
      <p><span class="tag">Projektstand · Dezember 2026</span></p>
      <p>Version <strong>0.1</strong>: Azure-Inventar über den Azure Resource Graph, Speicherung in Postgres, Web-Oberfläche mit Kennzahlen, Suche, Filtern und Detailansicht, Anmeldung mit Passwort und TOTP-Pflicht. Betrieb als ein Container mit Postgres per Docker Compose. Als Nächstes: Entra-ID-Identitäten und die ersten Regeln.</p>
      <p><a href="fahrplan.html">Zum Fahrplan</a></p>
    </div>
  </div>
</section>
:::

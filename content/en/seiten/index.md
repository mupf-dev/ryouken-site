title: Home
summary: Ryōken (猟犬, "tracking hound") – a self-hosted cloud security platform in Rust. A security graph of resources, identities, network, permissions and data reveals dangerous combinations and attack paths instead of long finding lists.
hero: ja
de: index
---
::: html
<section class="hero" aria-labelledby="hero-title">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Source-available · Rust · FSL-1.1-ALv2 · Version 0.1</p>
      <h1 id="hero-title">Not a thousand findings.<br><span class="hl">The three paths that matter.</span></h1>
      <p class="lead"><strong>Ryōken</strong> (猟犬, "tracking hound") is a self-hosted cloud security platform (CNAPP) written in Rust. It reads cloud environments with read-only access and builds a <strong>security graph</strong> of resources, identities, network, permissions and data. The goal: find and prioritise dangerous combinations and attack paths – instead of listing individual misconfigurations.</p>
      <div class="buttons">
        <a class="btn primary" href="features.html">What Ryōken does</a>
        <a class="btn" href="architecture.html">Architecture</a>
        <a class="btn" href="roadmap.html">Roadmap</a>
      </div>
      <ol class="flow" aria-label="How it works in brief">
        <li><b>Cloud</b></li><li>read-only collection</li><li>graph</li><li>rules</li><li><b>attack paths</b></li>
      </ol>
    </div>
    <div class="hero-art">
      <svg class="art" viewBox="0 0 520 400" role="img" aria-labelledby="art-t art-d">
        <title id="art-t">An attack path in the security graph</title>
        <desc id="art-d">Example graph with seven nodes. One path is highlighted: a virtual machine reachable from the internet with an open management port; its identity has write access to a storage account holding customer data. On their own these are three medium findings; together they form a critical attack path. Further nodes without findings: subnet, admin group, key vault and network rule.</desc>
        <circle class="ring" cx="451" cy="336" r="58" style="transform-origin: 451px 336px"/>
        <path class="wire" d="M260 156 C290 156 300 66 330 66"/>
        <path class="wire" d="M390 246 C410 246 420 166 440 166"/>
        <path class="wire" d="M130 170 C100 170 100 296 120 312"/>
        <path class="wire" d="M66 88 C66 230 24 230 24 250"/>
        <path class="wire" d="M66 88 C66 156 100 156 130 156"/><path class="wire" d="M195 182 C195 246 230 246 260 246"/><path class="wire" d="M325 272 C325 336 360 336 390 336"/>
        <path class="pulse" d="M66 88 C66 156 100 156 130 156"/><path class="pulse p2" d="M195 182 C195 246 230 246 260 246"/><path class="pulse p3" d="M325 272 C325 336 360 336 390 336"/>
        <rect class="dev-2" x="330" y="44" width="120" height="44" rx="5"/><text x="342" y="71">subnet · app</text>
        <rect class="dev-2" x="440" y="146" width="74" height="40" rx="5"/><text x="450" y="171">admins</text>
        <rect class="dev-2" x="40" y="300" width="128" height="40" rx="5"/><text x="52" y="325">key vault</text>
        <rect class="dev-2" x="6" y="250" width="100" height="36" rx="5"/><text x="18" y="273">NSG rule</text>
        <rect class="dev" x="10" y="40" width="112" height="48" rx="6"/><text class="t-strong" x="22" y="61">Internet</text><text x="22" y="78">public</text>
        <g class="float">
          <rect class="cloud" x="130" y="130" width="130" height="52" rx="6"/><text class="t-strong" x="142" y="152">VM · web-01</text><text x="142" y="170">port 22 open</text>
          <rect class="cloud" x="260" y="220" width="130" height="52" rx="6"/><text class="t-strong" x="272" y="242">Identity</text><text x="272" y="260">Contributor</text>
        </g>
        <rect class="cloud" x="390" y="310" width="122" height="52" rx="6"/><text class="t-strong" x="402" y="332">Storage</text><text x="402" y="350">customer data</text>
        <circle class="led" cx="500" cy="322" r="4"/>
        <rect class="dev" x="350" y="372" width="162" height="24" rx="4"/><text x="360" y="388">attack path · critical</text>
      </svg>
    </div>
  </div>
</section>

<div class="wrap stats-band">
  <ul class="stats" aria-label="Key facts">
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="6" cy="6" r="2"/><circle cx="18" cy="8" r="2"/><circle cx="9" cy="18" r="2"/><path d="M8 6.5l8 1.2M7 8l1.6 8M16.6 9.6l-6 7"/></svg></span><div><b>1 graph</b><span>resources, identities, network, permissions and data in one model</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg></span><div><b>Read-only</b><span>read permissions in the cloud are enough; Ryōken changes nothing there</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="4" y="6" width="16" height="12" rx="1"/><path d="M8 6V3M12 6V3M16 6V3M8 21v-3M12 21v-3M16 21v-3"/></svg></span><div><b>Rust</b><span>one container plus Postgres, web UI embedded</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg></span><div><b>Self-hosted</b><span>inventory and findings stay in your own environment</span></div></li>
  </ul>
</div>

<section class="section" aria-labelledby="problem">
  <div class="wrap split">
    <div>
      <p class="eyebrow">The problem</p>
      <h2 id="problem" class="h2-plain">Single findings say little. Combinations say everything.</h2>
      <p class="muted-lead">Classic scanners produce long lists: an open port here, an overly broad role there, a storage account without a customer-managed key. Each item on its own is "medium" – and teams drown in hundreds of them.</p>
      <p class="muted-lead">Danger arises when findings chain together: an internet-facing VM whose identity can write to a storage account holding customer data is a concrete attack path. Exactly these relationships appear in no list.</p>
    </div>
    <div>
      <p class="eyebrow">The approach</p>
      <h2 class="h2-plain">A security graph as the common language.</h2>
      <ul class="checks">
        <li><strong>Nodes</strong> are resources, identities, networks, roles and data stores.</li>
        <li><strong>Edges</strong> describe reachability, permissions, memberships and data access.</li>
        <li><strong>Rules</strong> flag weaknesses and misconfigurations on nodes.</li>
        <li><strong>Path search</strong> links findings into attack paths from the outside to valuable data.</li>
        <li><strong>Priority</strong> follows from the path, not from the single finding.</li>
      </ul>
      <p class="note">The graph core is in progress, see the <a href="roadmap.html">roadmap</a>.</p>
    </div>
  </div>
</section>

<section class="section alt" aria-labelledby="features-short">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Features</p>
      <h2 id="features-short">What runs today – and what comes next.</h2>
      <p>Ryōken grows in small, working steps. Version 0.1 collects Azure and shows the inventory; the security graph and rules follow.</p>
    </div>
    <ul class="features">
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M7 18a4 4 0 0 1-.6-8A6 6 0 0 1 18 9a4.5 4.5 0 0 1-.5 9z"/><path d="M12 11v6M9.5 14.5L12 17l2.5-2.5"/></svg></span><h3><span class="status-ok">available</span><br>Azure collection</h3><p>Resources, resource groups and subscriptions via Azure Resource Graph – read-only, with paging, retries on throttling and detection of deleted resources.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="1"/><path d="M3 9h18M9 9v11"/></svg></span><h3><span class="status-ok">available</span><br>Inventory UI</h3><p>Key figures per resource type and subscription, search, filters, a paged table and a detail view with all properties of a resource.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="10" rx="1"/><path d="M8 11V7a4 4 0 0 1 8 0v4M12 15v2"/></svg></span><h3><span class="status-ok">available</span><br>Secure sign-in</h3><p>Password (Argon2id) plus mandatory second factor (TOTP), protection against code reuse, lockout after failed attempts, strict content security policy.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M16 4a3 3 0 0 1 0 6M18 14c2 .7 3 2.8 3 6"/></svg></span><h3><span class="status-plan">planned</span><br>Identities</h3><p>Users, groups, service principals, managed identities and role assignments from Entra ID as nodes and edges in the graph.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="5" cy="6" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="19" cy="18" r="2"/><path d="M6.5 7.5l4 3M13.5 13.5l4 3"/></svg></span><h3><span class="status-plan">planned</span><br>Graph and attack paths</h3><p>Own in-memory graph core in Rust, path search from internet-facing entry points to sensitive data, prioritisation by path.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 4h10v16H9zM5 8h4M5 12h4M5 16h4"/></svg></span><h3><span class="status-plan">planned</span><br>Rules and reports</h3><p>Rule engine with core rules based on the CIS benchmarks, later compliance reports for BSI IT-Grundschutz and ISO 27001.</p></li>
    </ul>
    <p class="note">In detail: <a href="features.html">Features</a> · <a href="architecture.html">Architecture</a> · <a href="docs/index.html">Documentation</a>.</p>
  </div>
</section>

<section class="section" aria-labelledby="steps">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Roadmap</p>
      <h2 id="steps">Small steps towards a complete platform.</h2>
      <p>Each step is useful on its own. The order follows the value: first see what is there, then understand how it connects.</p>
    </div>
    <ol class="steps">
      <li><h3>Azure inventory</h3><p><span class="status-ok">done</span> Read-only collection, stored inventory, secure sign-in and web UI.</p></li>
      <li><h3>Identities and rules</h3><p><span class="status-run">next</span> Entra ID in the graph, first core rules, findings in the UI.</p></li>
      <li><h3>Attack paths</h3><p><span class="status-plan">planned</span> Graph core with path search, dangerous combinations, prioritisation.</p></li>
      <li><h3>Going broader</h3><p><span class="status-plan">planned</span> Agentless scanning, more providers, CIEM, IaC scanning, compliance reports, MCP server.</p></li>
    </ol>
    <p class="note">Details: <a href="roadmap.html">Roadmap</a>.</p>
  </div>
</section>

<section class="section cta" aria-labelledby="start-cta">
  <div class="wrap">
    <div>
      <p class="eyebrow">Get involved</p>
      <h2 id="start-cta">Join early.</h2>
      <p>Ryōken is just getting started. The source code will be published under the FSL-1.1-ALv2 once the first graph step is in place – every version automatically becomes Apache 2.0 after two years. Feedback on requirements, rules and providers is welcome now.</p>
      <div class="buttons">
        <a class="btn primary" href="contribute.html">Contribute &amp; contact</a>
        <a class="btn" href="contribute.html#license">License</a>
        <a class="btn" href="roadmap.html">Roadmap</a>
      </div>
    </div>
    <div class="status">
      <p><span class="tag">Project status · December 2026</span></p>
      <p>Version <strong>0.1</strong>: Azure inventory via Azure Resource Graph, storage in Postgres, web UI with key figures, search, filters and detail view, sign-in with password and mandatory TOTP. Runs as one container with Postgres via Docker Compose. Next up: Entra ID identities and the first rules.</p>
      <p><a href="roadmap.html">See the roadmap</a></p>
    </div>
  </div>
</section>
:::

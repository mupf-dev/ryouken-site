title: Architecture
summary: How Ryōken is built – Rust crates, Postgres plus an in-memory graph, data flow from collector via graph and rules to UI, API and MCP; read-only permissions, credentials only where it runs.
toc: ja
de: architektur
---
## Overview

Ryōken is a single Rust program with an embedded web UI that runs next to a Postgres database. The data flow is
always the same: **collector → store → graph → rules → UI, API and MCP.** Version 0.1 contains the first collector,
the store and the UI; the graph core and the rules are the next building blocks.

::: html
<figure class="diagram">
<svg viewBox="0 0 760 300" role="img" aria-labelledby="arch-t arch-d">
  <title id="arch-t">Data flow in Ryōken</title>
  <desc id="arch-d">On the left the collectors: Azure via Azure Resource Graph is available, Entra ID and more providers are planned. They write into Postgres, which persists inventory, nodes, edges and history. From there the planned graph core loads the graph into memory; the planned rule engine flags findings that the graph core links into attack paths. On the right the outputs: web UI and API are available, an MCP server is planned. Solid borders mean available, dashed borders planned.</desc>
  <defs><marker id="ar-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path class="arrowhead" d="M0,0 L10,5 L0,10 z"/></marker></defs>
  <text class="s" x="10" y="18">Collectors · read-only</text>
  <rect class="box2" x="10" y="30" width="160" height="50"/><text class="b" x="22" y="52">Azure</text><text class="s" x="22" y="69">Resource Graph</text>
  <rect class="box3 dash" x="10" y="100" width="160" height="50"/><text class="b" x="22" y="122">Entra ID</text><text class="s" x="22" y="139">identities, roles</text>
  <rect class="box3 dash" x="10" y="170" width="160" height="50"/><text class="b" x="22" y="192">More providers</text><text class="s" x="22" y="209">Hetzner, K8s, AWS, GCP</text>
  <path class="ln" d="M170 55 C188 55 186 115 206 115M170 125 H206M170 195 C188 195 186 135 206 135" marker-end="url(#ar-ah)"/>
  <rect class="box2" x="208" y="95" width="140" height="60"/><text class="b" x="220" y="118">Postgres</text><text class="s" x="220" y="135">inventory, nodes,</text><text class="s" x="220" y="148">edges, history</text>
  <path class="ln" d="M348 112 C366 112 364 68 386 68M348 138 C366 138 364 178 386 178" marker-end="url(#ar-ah)"/>
  <rect class="box3 dash" x="388" y="40" width="150" height="56"/><text class="b" x="400" y="63">Graph core</text><text class="s" x="400" y="80">in memory, path search</text>
  <rect class="box3 dash" x="388" y="150" width="150" height="56"/><text class="b" x="400" y="173">Rule engine</text><text class="s" x="400" y="190">findings (CIS-based)</text>
  <path class="ln" d="M463 150 V100" marker-end="url(#ar-ah)"/>
  <path class="ln" d="M538 68 C566 68 566 55 596 55M538 68 C566 68 566 125 596 125M538 178 C566 178 566 195 596 195" marker-end="url(#ar-ah)"/>
  <text class="s" x="598" y="18">Outputs · sign-in required</text>
  <rect class="box2" x="598" y="30" width="152" height="50"/><text class="b" x="610" y="52">Web UI</text><text class="s" x="610" y="69">Svelte, embedded</text>
  <rect class="box2" x="598" y="100" width="152" height="50"/><text class="b" x="610" y="122">API</text><text class="s" x="610" y="139">JSON, session</text>
  <rect class="box3 dash" x="598" y="170" width="152" height="50"/><text class="b" x="610" y="192">MCP server</text><text class="s" x="610" y="209">for AI assistants</text>
  <rect class="box2" x="10" y="256" width="26" height="18"/><text class="s" x="44" y="270">available (version 0.1)</text>
  <rect class="box3 dash" x="210" y="256" width="26" height="18"/><text class="s" x="244" y="270">planned</text>
</svg>
<figcaption>Data flow: collector → store → graph → rules → UI, API and MCP.</figcaption>
</figure>
:::

## Principles {#principles}

- **Read-only in the cloud.** Collectors read configuration and metadata; Ryōken changes nothing in the monitored
  environments. For Azure, a reader role is enough.
- **Credentials only where it runs.** Credentials for cloud providers are passed to the running instance as
  environment variables – they are not stored in the database, the source code or the image.
- **Self-hosted.** Inventory, graph and findings stay in your own environment; there is no vendor cloud service that
  receives data.
- **In-house core.** Graph, prioritisation, UI, API and MCP are built in Rust. External tools (such as a
  vulnerability scanner) only sit behind exchangeable interfaces.
- **One program, one container.** Server, UI and command line live in one binary.

## Rust crates {#crates}

The code is a Cargo workspace. Each concern has its own crate:

| Crate | Purpose | Status |
|---|---|---|
| `ryouken-model` | shared data model: resources, later nodes, edges, findings | available |
| `ryouken-store` | Postgres access, migrations, inventory, sessions, users | available |
| `ryouken-collect-azure` | Azure, read-only, via Azure Resource Graph | available |
| `ryouken-server` | HTTP server, API, sign-in, serving the UI, command line; later MCP | available |
| `ryouken-graph` | in-memory graph core, path search | planned |
| `ryouken-rules` | rule engine and core rules | planned |
| `ryouken-scan` | scanner interface for agentless scanning | planned |

The web UI is a Svelte project alongside. It is compiled to static files at build time and embedded in the binary –
no Node service runs in production.

## Storage: Postgres plus an in-memory graph {#storage}

Ryōken separates **persistent storage** from **fast traversal**:

- **Postgres** is the only persistent source: today the inventory with first and last sighting of every resource and
  the collector runs, in future also nodes, edges and their history.
- **In-memory graph core** (planned): for path search, Ryōken loads the graph into its own Rust data structures.
  Queries such as "reachable from outside → identity with write access → sensitive data" run there without asking
  the database at every hop.

A dedicated graph database is deliberately not planned. Postgres is well known, easy to back up and sufficient as
persistent storage; the graph logic stays in the Rust core.

## A collector run {#run}

1. The collector signs in to the provider with the credentials from the environment.
2. It queries all resources, resource groups and subscriptions page by page and retries throttled requests.
3. Results are stored in one transaction: new resources created, known ones updated, those no longer seen marked as
   deleted – only in subscriptions that were read completely.
4. The run is logged with timestamps and counters; the UI shows the latest run.

## Operations {#operations}

- **Container:** multi-stage build, runtime image without a shell (distroless), runs without root privileges,
  built-in health check.
- **Docker Compose:** Ryōken and Postgres, with a TLS reverse proxy in front.
- **Command line:** create or reset users (TOTP secret shown once), start a collector run, check health.
- **Web server hardening:** strict content security policy, HSTS, protection against framing, no caching of API responses.

More on the security model: [documentation](docs/security-model.html).

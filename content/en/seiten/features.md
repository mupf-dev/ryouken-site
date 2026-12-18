title: Features
summary: What Ryōken does in version 0.1 – Azure inventory, web UI, secure sign-in – and which features are planned.
toc: ja
de: funktionen
---
## Overview

Ryōken is a self-hosted cloud security platform (CNAPP). Its core value is the **security graph**: resources,
identities, network, permissions and data are connected as nodes and edges. From this, dangerous combinations and
attack paths can be derived and prioritised – instead of listing hundreds of individual findings at equal weight.

Ryōken grows in small steps. This page therefore clearly separates what is **available today**
(version 0.1, December 2026) from what is **planned**.

| Area | Status |
|---|---|
| Collect Azure resources (Azure Resource Graph) | available |
| Inventory in Postgres, detection of deleted resources | available |
| Web UI: key figures, search, filters, table, detail view | available |
| Sign-in with password and mandatory TOTP | available |
| Runs as one container plus Postgres (Docker Compose) | available |
| Entra ID identities and role assignments | planned (next step) |
| Rule engine with core rules (based on CIS) | planned (next step) |
| Graph core, dangerous combinations, attack paths | planned |
| Agentless vulnerability scanning (snapshot → SBOM → OSV/NVD) | planned |
| More providers: Hetzner, Kubernetes, AWS, GCP | planned |
| CIEM, IaC scanning, compliance reports, MCP server | planned |

## Available: Azure inventory {#azure}

Ryōken reads Azure environments **strictly read-only** through Azure Resource Graph. A single query returns
resources, resource groups and subscriptions in one pass, across several subscriptions.

- **Paging:** large environments are queried page by page until all records are in.
- **Throttling:** on throttling (HTTP 429) or server errors, Ryōken waits for the time the service asks for and
  retries instead of aborting the run.
- **Deleted resources:** each run records which resources it has seen. Whatever no longer appears in a fully
  collected subscription is marked as deleted – inside one database transaction, so an aborted run marks nothing wrongly.
- **Signing in to Azure:** with a service principal holding a reader role or a short-lived access token.
  Ryōken needs no write permissions.

## Available: inventory UI {#ui}

The web UI (Svelte) is embedded in the program and served by the Rust server – no separate Node service at runtime.

- **Key figures:** total number of resources, per resource type and per subscription (with display names).
- **Search and filters:** search in names and resource IDs, filters by resource type and subscription.
- **Table:** name, type, resource group, region and subscription, paged.
- **Detail view:** type, resource ID, subscription, region, first and last seen, tags and all properties as Azure returns them.

## Available: sign-in and hardening {#sign-in}

A security platform holds a map of your own attack surface. Ryōken therefore protects access strictly from day one:

- **Password** stored as an Argon2id hash, **second factor (TOTP) is mandatory** – there is no sign-in without it.
- **No code reuse:** a TOTP code that has been used once is never accepted again.
- **Lockout after failed attempts:** after several failures, sign-in for the account is temporarily blocked.
- **Sessions:** random session keys, stored only as a hash; cookie with `HttpOnly`, `Secure` and `SameSite=Strict`, limited lifetime.
- **Strict content security policy** without inline scripts, plus `X-Frame-Options`, HSTS and `Referrer-Policy`.
- Users are created on the command line; the TOTP secret is shown once at that moment.

## Planned: identities from Entra ID {#identities}

A collector for Entra ID brings users, groups, service principals, managed identities and role assignments into the
graph. Only then does it become visible *who* or *what* can access a resource – the foundation for attack paths.

## Planned: security graph and attack paths {#graph}

An in-house graph core in Rust keeps the graph in memory and searches for paths: from internet-facing entry points
via identities and permissions to sensitive data. Findings that would each be "medium" become visible as one
connected risk and are prioritised by path. Nodes, edges and history are persisted in Postgres. The UI gets a graph view.

## Planned: rule engine {#rules}

Core rules based on the CIS benchmarks check node configurations (e.g. internet-facing management ports, missing
encryption, overly broad roles). Rules produce findings that the graph links into paths.

## Planned: agentless scanning {#scan}

No agents on the machines: Ryōken creates disk snapshots, derives a software bill of materials (SBOM) and matches it
against vulnerability databases (OSV, NVD). Initially a proven scanner does the work behind an exchangeable interface,
later an in-house implementation. Whether and how snapshots are created will be decided separately before this step –
until then, read permissions are enough.

## Planned: further areas {#more}

- **More providers:** Hetzner Cloud, Kubernetes, AWS, GCP.
- **CIEM:** evaluate effective permissions of identities and find excessive ones.
- **IaC scanning:** check infrastructure code before it is rolled out.
- **Compliance reports:** BSI IT-Grundschutz and ISO 27001.
- **MCP server:** make graph and findings queryable for AI assistants – read-only, with the same permissions as in the UI.

Order and status: [Roadmap](roadmap.html).

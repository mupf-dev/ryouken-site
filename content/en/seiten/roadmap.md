title: Roadmap
summary: How Ryōken evolves step by step – from the Azure inventory via identities and rules to attack paths, scanning and more providers.
toc: ja
de: fahrplan
---
## Principle

Ryōken is built in **small, working steps**. Each step ends with a usable version that is tested in our own
operation. The order follows the value: inventory first, then identities and rules, then linking them into attack
paths. We deliberately do not give dates.

| Step | Content | Status |
|---|---|---|
| 1 | Azure inventory, secure sign-in, inventory UI | done (version 0.1, December 2026) |
| 2 | Entra ID identities, core rules, findings | next |
| 3 | Graph core, dangerous combinations, attack paths | planned |
| 4 | Agentless scanning (snapshot → SBOM → OSV/NVD) | planned |
| 5 | More providers: Hetzner, Kubernetes, AWS, GCP | planned |
| 6 | CIEM, IaC scanning, compliance reports, MCP server | planned |

## Step 1: Azure inventory (done) {#step-1}

- Read-only collection of Azure via Azure Resource Graph: resources, resource groups, subscriptions.
- Paging, retries on throttling, detection of deleted resources.
- Inventory in Postgres, web UI with key figures, search, filters, table and detail view.
- Sign-in with password (Argon2id) and mandatory TOTP, lockout after failed attempts, strict CSP.
- Runs as one container (distroless, without root privileges) plus Postgres via Docker Compose.

## Step 2: identities and rules (next) {#step-2}

- Collector for Entra ID: users, groups, service principals, managed identities, role assignments.
- Store resources and identities as nodes and edges of the graph.
- Rule engine with around 30 core rules based on the CIS benchmarks.
- Findings in the UI, per resource and as a list.

## Step 3: attack paths {#step-3}

- In-house in-memory graph core in Rust; Postgres remains the persistent store for nodes, edges and history.
- Graph queries for dangerous combinations, e.g. "reachable from the internet" + "identity with write access" + "sensitive data".
- Path search and prioritisation by path instead of by single finding.
- Graph view in the UI.

## Step 4: agentless scanning {#step-4}

- Disk snapshots, a software bill of materials (SBOM) derived from them, matched against OSV and NVD.
- Initially a proven scanner behind an exchangeable interface, in the long run an in-house implementation in Rust.
- Vulnerabilities flow into the graph as findings and sharpen attack paths.
- The permissions this requires (creating snapshots) will be decided separately before this step.

## Step 5: more providers {#step-5}

Hetzner Cloud and Kubernetes first, then AWS and GCP. Each provider is a separate collector writing into the same
graph model – rules and path search then work across providers.

## Step 6: breadth of the platform {#step-6}

- **CIEM:** compute effective permissions, find unused and excessive ones.
- **IaC scanning:** check Terraform and other infrastructure definitions before roll-out.
- **Compliance reports:** BSI IT-Grundschutz and ISO 27001, derived from rules and graph.
- **MCP server:** graph, findings and paths queryable for AI assistants – read-only.

## Publishing the source code {#source}

The source code will be published under the FSL-1.1-ALv2 once the foundations are stable. Until then, this website
reports on progress. More on the license: [Contribute](contribute.html#license).

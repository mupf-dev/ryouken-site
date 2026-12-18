title: The security graph
summary: Concepts and idea behind Ryōken – nodes, edges, findings, dangerous combinations and attack paths.
group: konzept
order: 10
quelle: Project description and decisions
de: sicherheitsgraph
---
## Why a graph?

Cloud environments consist of many small building blocks: virtual machines, networks, storage accounts, databases,
identities, roles. Security problems rarely arise in a single block, but in the **connection** of several: an open
port is only urgent if the machine behind it has an identity that can reach something valuable.

Lists of individual findings do not capture these connections. A graph does: every building block is a node, every
relationship an edge. Questions such as "What is reachable from outside and can write customer data?" become path queries.

## Concepts

| Term | Meaning |
|---|---|
| Node | a building block of the environment: resource, identity, network, role, data store |
| Edge | a relationship: "reachable from", "has role on", "is member of", "reads/writes" |
| Finding | a weakness on a node, detected by a rule or a scan |
| Dangerous combination | several findings and edges that together result in a much higher risk |
| Attack path | a chain of edges from an entry point (e.g. the internet) to a valuable target |
| Priority | urgency derived from the path – not only from the single finding |

## An example

1. A virtual machine has a public address; a network rule allows the management port from the internet.
2. A managed identity is assigned to the machine.
3. This identity has the "Contributor" role on a storage account.
4. The storage account holds customer data.

Each of these facts alone yields at most a medium finding. Read as a path, the result is: whoever takes over the
machine can read and change customer data. Ryōken is meant to show exactly this path as **one** critical entry – with
all nodes involved, so it is clear where it is cheapest to break it.

## What version 0.1 contains

Version 0.1 lays the foundation: resources from Azure are collected completely and kept current. Identities, edges,
rules and path search follow in the next steps, see the [roadmap](../roadmap.html).

## Where the data comes from

- **Collectors** read provider APIs read-only – Azure first, then Entra ID, Hetzner Cloud, Kubernetes, AWS and GCP.
- **Rules** evaluate configurations, based on the CIS benchmarks.
- **Scans** (planned) add vulnerabilities in installed software, without agents on the machines.

All sources write into the same model. That is why rules and path search will later also work across providers –
for example from a Kubernetes cluster to a database in another cloud.

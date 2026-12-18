title: Security model and operations
summary: How Ryōken protects itself – read-only permissions, handling of credentials, sign-in with mandatory TOTP, web server hardening and running as a container.
group: betrieb
order: 10
quelle: Project description and decisions
de: sicherheitsmodell
---
## Why Ryōken itself must be well protected

A cloud security platform holds a complete map of your environment – and later its weaknesses and attack paths too.
For attackers, that is a valuable blueprint. Ryōken is therefore designed from the start around a small, well
protected access surface.

## Read permissions instead of write permissions

- Collectors only need **read permissions** in the cloud. For Azure, a reader role on the desired subscriptions is enough.
- Ryōken changes nothing in the monitored environments. Remediation stays with the people responsible and their usual tools.
- The planned agentless scanning will need additional permissions (snapshots). This will be decided separately
  before that step; until then, read permissions remain sufficient.

## Credentials

- Provider credentials are passed to the instance **as environment variables where it runs** – for example the
  details of a service principal or a short-lived access token.
- They are neither stored in the database nor baked into the container image or the source code.

## Sign-in

- **Passwords** are stored as Argon2id hashes.
- **Second factor is mandatory:** time-based one-time codes (TOTP) per RFC 6238, compatible with common
  authenticator apps. The secret is shown once when a user is created.
- **Never twice:** a code that has already been used is rejected, even within its validity window.
- **Lockout after failed attempts:** after repeated failures, sign-in for the account is blocked for a while.
- **No hints for attackers:** even for an unknown e-mail address a password hash is verified, so the response time
  reveals nothing.
- **Sessions:** random keys, stored in the database only as a hash; cookie with `HttpOnly`, `Secure` and
  `SameSite=Strict`, limited lifetime, signing out deletes the session on the server.
- Users are created on the instance's command line – there is no open registration.

## Web server hardening

| Measure | Purpose |
|---|---|
| Content security policy with own sources only, no inline scripts | makes cross-site scripting harder |
| Framing by other sites forbidden | prevents clickjacking |
| HSTS | enforces encrypted connections |
| `Referrer-Policy: no-referrer`, `X-Content-Type-Options: nosniff` | no address leakage, no type sniffing |
| No caching of API responses | no inventory data in caches |

## Operations

- **One container** for server, UI and command line, built on a minimal runtime image without a shell (distroless),
  running without root privileges, with a built-in health check.
- **Postgres** as the database, run together via Docker Compose.
- **Reverse proxy** with TLS in front; the instance itself does not need to be publicly reachable.
- **Backup:** backing up the Postgres database is enough; the future in-memory graph is rebuilt from it.

## Reporting vulnerabilities

Please report confidentially, as described on the [Contribute](../contribute.html#security) page.

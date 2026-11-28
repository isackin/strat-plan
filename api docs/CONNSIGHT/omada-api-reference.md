# Omada API reference

**Last updated:** 2026-11-27  
**Platform:** TP-Link Omada Controller OpenAPI as used by this NMS  
**Inventory lock:** [inventory/omada-paths.md](inventory/omada-paths.md)  
**Conventions:** [conventions.md](conventions.md)

Canonical reference for Omada controller paths and NMS wrappers. Topology phase notes remain under [`documentation/topology/`](../topology/); this document is the path/auth contract for integrators.

---

## 1. Controller authentication

| Field | Value |
| --- | --- |
| Token URL | `POST {baseUrl}/openapi/authorize/token?grant_type=client_credentials` |
| Body | `{ omadacId, client_id, client_secret }` |
| Request header | `Authorization: AccessToken=<token>` |
| Token cache | In-process; expires at `expiresIn - 60s` (default `expiresIn` 3600 if missing) |
| Connection test | Forces fresh token (`omadaSites`) so the secret is verified |
| Credentials | `baseUrl`, `omadacId`, `clientId`, `clientSecret`, `omadaSiteId` (+ optional device trust PEM) |
| Rate budget | ~120 ms minimum gap per controller (`withOmadaBudget`) |
| Source | `lib/location-providers/omada.ts`, `omada-budget.ts`, `lib/providers/credential-schemas.ts` |

Site path prefix used by most helpers:

```text
/openapi/v1/{omadacId}/sites/{omadaSiteId}
```

MAC addresses in path segments are hyphenated uppercase (e.g. `AA-BB-CC-DD-EE-FF`) via `omadaPathMac`.

Device credentials stay on the NMS server. Browsers call `/api/omada-*` or `/api/location` with an NMS session only.

---

## 2. Production OpenAPI paths

`{site}` = site prefix above. All of these are constructed in `lib/location-providers/omada.ts`.

### Auth and sites

| Method | Path | Purpose |
| --- | --- | --- |
| POST | `/openapi/authorize/token?grant_type=client_credentials` | Obtain AccessToken |
| GET | `/openapi/v1/{omadacId}/sites?page=&pageSize=` | List controller sites / connection test |

### Inventory and topology

| Method | Path | Purpose | Mutability |
| --- | --- | --- | --- |
| GET | `{site}/devices?page=&pageSize=` | Adopted switch/AP/gateway inventory | read |
| POST | `{site}/devices/uplink-info` | Controller-reported uplinks (body: device MACs) | read |
| GET | `{site}/switches/ports/overview?page=&pageSize=` | Switch port status overview | read |
| GET | `{site}/switches/ports/counters?page=&pageSize=` | Port counters (worker / bandwidth) | read |
| GET | `{site}/clients?page=&pageSize=` | Wireless/wired clients page | read |
| GET | `{site}/clients?page=&pageSize=&searchKey=` | Client search | read |
| GET | `{site}/aps/{mac}/lan-traffic-info` | AP LAN traffic | read |
| GET | `{site}/aps/{mac}/speed-test-result` | Last AP speed-test result | read |
| GET | `{site}/grid/devices/pending?page=&pageSize=` | Pending / unadopted devices | read |
| GET | `{site}/devices/{mac}/latest-firmware-info` | Per-device firmware comparison | read |

### Acts (write)

| Method | Path | Purpose | Mutability |
| --- | --- | --- | --- |
| POST | `{site}/devices/{mac}/reboot` | Reboot device | write |
| POST | `{site}/switches/{mac}/ports/{port}/poe-reset` | PoE cycle (single port) | write |
| POST | `{site}/switches/{mac}/multi-ports/poe-recovery` | PoE recovery (multi-port) | write |

Typical client pagination bounds in helpers (server-side clamps):

| Helper | Page | Page size |
| --- | --- | --- |
| `omadaClientsPage` | 1–500 | 1–100 (default 100) |
| `omadaPendingDevices` | 1–100 | 1–50 (default 20) |
| `omadaTopClientsByTraffic` | scans up to 5 pages × 500, max 2000 rows; limit 1–50 | |
| Discovery collectors | often pageSize 500 | |

---

## 3. Probe-only paths

Allowlisted in `lib/location-providers/omada-capabilities.ts` and exercised by `scripts/omada-capability-probe.ts`. **Not** wrapped as production product helpers in `omada.ts`.

| Method | Path template | Probe id |
| --- | --- | --- |
| GET | `{site}/switches/ports/poe-info` | `ports-poe-info` |
| GET | `{site}/gateways/{mac}/wan-status` | `gateway-wan-status` |
| GET | `{site}/devices/incidents` | `devices-incidents` |

Capability snapshots (`capabilities.statusById`) gate several NMS wrappers (e.g. clients unsupported → `422`).

---

## 4. NMS wrapper routes

All are **NMS-tenant**, **Session**, **site-scoped** (`siteId` query required). Permissions from `lib/endpoint-permissions.ts` (legacy) / page maps in `lib/permissions.ts`.

### GET `/api/omada-clients`

| Field | Value |
| --- | --- |
| Permission | `network.read` |
| Upstream | Live `…/clients` (and top ranking scan) |
| Query | `siteId` (required); `view=top` + `limit` (1–50 effective); or `page`, `pageSize`, `q` (searchKey) |
| Empty / gates | Not configured → empty with `configured:false`; clients capability `unsupported` → `422` |
| Source | `app/api/omada-clients/route.ts` |

### GET `/api/omada-health`

| Field | Value |
| --- | --- |
| Permission | `monitoring.read` |
| Data | Stored switch/AP online samples + capability snapshot (`omadaSiteHealth`) — not a live OpenAPI round-trip for counts |
| Query | `siteId` |
| Source | `app/api/omada-health/route.ts`, `lib/omada-health.ts` |

### GET `/api/omada-traffic`

| Field | Value |
| --- | --- |
| Permission | `monitoring.read` |
| Data | `metric_samples` written by `lib/worker/omada-poller.ts` (port counters / AP LAN deltas) |
| Query | `siteId`; `view=latest` (bounded latest device rates); or `period=hour|day|week`, `mac`, optional `port` |
| Gates | Port series requires ports-counters capability not `unsupported` (`422`) |
| Bounds | Latest view lookback 20 minutes, subject limit 400 |
| Source | `app/api/omada-traffic/route.ts` |

### GET `/api/omada-lifecycle`

| Field | Value |
| --- | --- |
| Permission | `network.read` |
| Query | `siteId`; `section=pending` (`page`, `pageSize`) or `section=firmware` (`mac`) |
| Upstream | `…/grid/devices/pending` or `…/devices/{mac}/latest-firmware-info` |
| Gates | Capability blocked → `422` |
| Source | `app/api/omada-lifecycle/route.ts` |

### GET, POST `/api/location`

| Field | Value |
| --- | --- |
| Permission | read: `security.read` or `sites.read`; write: `sites.manage` |
| Purpose | Location / Omada controller configuration for a site |
| Source | `app/api/location/route.ts`, `lib/omada-setup-request.ts` |

### Typical wrapper statuses

| Status | Meaning |
| --- | --- |
| 400 | Missing/invalid `siteId`, section, MAC, period, port |
| 404 | Site not accessible, or Omada not configured (traffic) |
| 422 | Capability probe marks surface unsupported/blocked |
| 502 | `OmadaError` from controller |
| 503 | Unexpected failure |

---

## 5. Worker and adapter

| Module | Role |
| --- | --- |
| `lib/worker/omada-poller.ts` | Job `pollOmadaTraffic`: inventory, pending count, port counters, AP LAN traffic → `metric_samples` |
| `lib/providers/omada/adapter.ts` | Site provider `kind=omada` (`location_controller`): validate, `testConnection` → `omadaSites` |
| `lib/providers/omada/collect.ts` | Topology discovery + inventory metric collect |
| `lib/location-providers/omada-capabilities.ts` | Live capability matrix |
| `scripts/omada-capability-probe.ts` | CLI probe / evidence |

Omada is a **location controller**, not an edge NGFW. Edge routes under `/api/sites/{id}/edge/…` are FortiGate/Sangfor-oriented; Omada traffic/clients/lifecycle use the wrappers above.

---

## 6. Related docs

| Doc | Role |
| --- | --- |
| [inventory/omada-paths.md](inventory/omada-paths.md) | Path lock |
| [topology/omada-openapi-topology.md](../topology/omada-openapi-topology.md) | Topology OpenAPI contract notes |
| [topology/omada-phase0-evidence-lock.md](../topology/omada-phase0-evidence-lock.md) | Probe process |
| [topology/evidence/omada-capability-probe.json](../topology/evidence/omada-capability-probe.json) | Redacted probe evidence |

---

## 7. Counts

| Set | Count |
| --- | --- |
| Production OpenAPI path patterns | 15 |
| Probe-only extras | 3 |
| Dedicated `omada-*` NMS routes | 4 |
| Related setup route | `/api/location` |

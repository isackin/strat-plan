# Omada OpenAPI path inventory (Phase 0 lock)

**Locked:** 2026-11-27  
**Scope:** Controller OpenAPI paths constructed in NMS code.  
**Site prefix:** `/openapi/v1/{omadacId}/sites/{omadaSiteId}` (`omadaSitePath` in `lib/location-providers/omada.ts`).  
**MAC form in paths:** hyphenated uppercase via `omadaPathMac`.

## Auth

| Item | Value | Source |
| --- | --- | --- |
| Token | `POST /openapi/authorize/token?grant_type=client_credentials` | `lib/location-providers/omada.ts` |
| Body | `omadacId`, `client_id`, `client_secret` | same |
| Request header | `Authorization: AccessToken={token}` | same |
| Credentials | `baseUrl`, `omadacId`, `clientId`, `clientSecret`, `omadaSiteId` | `lib/providers/credential-schemas.ts` |

## Production client paths (`lib/location-providers/omada.ts`)

`{site}` = site prefix above.

| Method | Path pattern | Helper / use |
| --- | --- | --- |
| POST | `/openapi/authorize/token?grant_type=client_credentials` | `omadaAccessToken` |
| GET | `/openapi/v1/{omadacId}/sites?page=&pageSize=` | `omadaSites` / connection test |
| GET | `{site}/devices?page=&pageSize=` | device inventory |
| POST | `{site}/devices/uplink-info` | uplink map |
| GET | `{site}/switches/ports/overview?page=&pageSize=` | port overview |
| POST | `{site}/devices/{mac}/reboot` | reboot act |
| POST | `{site}/switches/{mac}/ports/{port}/poe-reset` | PoE reset |
| POST | `{site}/switches/{mac}/multi-ports/poe-recovery` | PoE recovery |
| GET | `{site}/clients?page=&pageSize=` | clients page |
| GET | `{site}/clients?page=&pageSize=&searchKey=` | client search |
| GET | `{site}/switches/ports/counters?page=&pageSize=` | port counters |
| GET | `{site}/aps/{mac}/lan-traffic-info` | AP LAN traffic |
| GET | `{site}/aps/{mac}/speed-test-result` | AP speed-test result (read) |
| GET | `{site}/grid/devices/pending?page=&pageSize=` | pending devices |
| GET | `{site}/devices/{mac}/latest-firmware-info` | firmware info |

## Probe allowlist (`lib/location-providers/omada-capabilities.ts`)

Includes all production paths above, plus:

| Method | Path template | Probe id | In production helpers? |
| --- | --- | --- | --- |
| GET | `{site}/switches/ports/poe-info` | `ports-poe-info` | No |
| GET | `{site}/gateways/{mac}/wan-status` | `gateway-wan-status` | No |
| GET | `{site}/devices/incidents` | `devices-incidents` | No |

## NMS wrapper routes

| Method | NMS path | File | Upstream / data |
| --- | --- | --- | --- |
| GET | `/api/omada-clients` | `app/api/omada-clients/route.ts` | live Omada clients |
| GET | `/api/omada-health` | `app/api/omada-health/route.ts` | stored metrics + capability snapshot |
| GET | `/api/omada-traffic` | `app/api/omada-traffic/route.ts` | `metric_samples` (worker-fed) |
| GET | `/api/omada-lifecycle` | `app/api/omada-lifecycle/route.ts` | pending / firmware sections |
| GET, POST | `/api/location` | `app/api/location/route.ts` | location controller setup (Omada) |

## Supporting modules

| Module | Role |
| --- | --- |
| `lib/location-providers/omada.ts` | OpenAPI client |
| `lib/location-providers/omada-capabilities.ts` | Probe matrix |
| `lib/location-providers/omada-budget.ts` | Request spacing |
| `lib/providers/omada/` | Site adapter + collect |
| `lib/worker/omada-poller.ts` | Traffic poll job |
| `scripts/omada-capability-probe.ts` | CLI probe |

## Counts (this lock)

| Set | Count |
| --- | --- |
| Production OpenAPI path patterns | 15 |
| Probe-only extras | 3 |
| Dedicated `omada-*` NMS routes | 4 |

## Reference

Canonical prose: [`../omada-api-reference.md`](../omada-api-reference.md) (Phase 3).

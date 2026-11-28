# Sangfor Athena path inventory (Phase 0 lock)

**Locked:** 2026-11-27  
**Scope:** Athena resources the NMS invokes, vs watch-catalog-only entries.  
**URL shapes:**  
- v1: `/api/v1/namespaces/{namespace}/{resource}`  
- batch: `/api/batch/v1/namespaces/{namespace}/{resource}`  
**Default namespace:** `public` (`SANGFOR_AUTH` in `lib/providers/sangfor/scope.ts`).  
**List params:** `_start`, `_length` (max 200), plus surface-specific filters.

## Auth

| Item | Value | Source |
| --- | --- | --- |
| Model | session-cookie-after-login | `SANGFOR_AUTH` |
| Login | `POST …/login` body `{ name, password }` | `lib/providers/sangfor/client.ts` |
| Logout | `POST …/logout` | same |
| Keepalive | `GET …/keepalive` | same |
| Cookie | `token=<loginResult.token>` | same |
| Re-auth codes | `1003`, `1012` | `SANGFOR_AUTH` |
| Password expired | business code `1010` | client / home-health handling |
| Credentials | `host`, `username`, `password`, optional `namespace` | `credential-schemas.ts` |

## Invoked resources (call sites found)

Paths shown as resource segments under `/api/v1/namespaces/{ns}/` unless `batch` noted.

### Session / identity

| Method | Resource | Source |
| --- | --- | --- |
| POST | `login` | `client.ts` |
| POST | `logout` | `client.ts` |
| GET | `keepalive` | `client.ts` |
| GET | `systemversion` | `client.ts`, `feeds.ts`, `metrics.ts`, `home-health.ts` |
| GET | `accountpasswdpolicy` | `client.ts` connection test |

### Health / home

| Method | Resource | Source |
| --- | --- | --- |
| GET | `cpuusage` | `metrics.ts`, `home-health.ts` |
| GET | `memoryusage` | `metrics.ts`, `home-health.ts` |
| GET | `diskusage` | `metrics.ts`, `home-health.ts` |
| GET | `uptimes` | `metrics.ts`, `home-health.ts` |
| GET | `cpuusages` | `home-health.ts` |
| GET | `memoryusages` | `home-health.ts` |
| GET | `system/ha/GlobalState` | `home-health.ts` |

### Discovery / topology feeds

| Method | Resource | Source |
| --- | --- | --- |
| GET | `status/interfacesinfo` | `feeds.ts`, `metrics.ts`, `edge-traffic.ts` |
| GET | `lldp/neighbors` | `feeds.ts` |
| GET | `arps` | `feeds.ts`, `edge-arp.ts`, `edge-devices.ts` |
| GET | `arp` | `feeds.ts` |
| GET | `routes/ipv4` | `feeds.ts`, `edge-routes.ts` |
| GET | `iptraffics` | `feeds.ts`, `edge-devices.ts`, `edge-traffic.ts` |
| GET | `assetlist` | `asset-devices.ts` |

### Edge analytics / surfaces

| Method | Resource | Source |
| --- | --- | --- |
| GET | `topapptraffics` | `edge-traffic.ts` |
| GET | `sessionnumbers` | `edge-traffic.ts` |
| GET | `interfacetraffics` | `edge-traffic.ts` |
| GET | `securitys` | `read-surfaces.ts` (policies) |
| GET | `appcontrols/policys` | `read-surfaces.ts` |
| GET | `nats` | `read-surfaces.ts` |
| GET | `sessiondetails` | `read-surfaces.ts` / sessions |
| GET | `getvpnstatlist` | `read-surfaces.ts` / vpn-stats |
| GET | `alarm/message` | `edge-alarms.ts`, `syslog.ts` |
| GET | `blockip` | `blockip-read.ts` |
| GET | `blockiptime` | `blockip-read.ts` |

### DHCP / DNS / address objects

| Method | Resource | Source |
| --- | --- | --- |
| GET | `dhcp4` | `edge-dhcp-servers.ts` |
| GET | `dhcp4status/server` | `edge-dhcp-leases.ts` |
| GET | `dhcp6` | `edge-dhcp-leases.ts` |
| GET | `dhcp6status/server/{name}` | `edge-dhcp-leases.ts` |
| GET | `dnsmappings` | `edge-dns-mappings.ts` |
| GET | `dnsmapprefix` | `edge-dns-map-prefixes.ts` |
| GET | `ipgroups` | `edge-address-objects.ts` |

### Mutating / side channels

| Method | Family | Resource | Source |
| --- | --- | --- | --- |
| POST | batch | `blockip` | `security-act.ts` (block / quarantine) |
| POST | batch | `blockip?_method=DELETE` | `security-act.ts` (unblock) |
| POST | v1 | `ftp` | `ftp-export.ts` |
| POST | v1 | `syslog` | `syslog.ts` |
| PATCH | v1 | `dhcp4/lease/control` | `clear-dhcp-leases.ts` |
| PATCH | v1 | `dhcp6/lease/{name}` | `clear-dhcp-leases.ts` |

## Watch-catalog entries not confirmed as NMS call sites

From `SANGFOR_WATCH_ENDPOINTS` in `lib/providers/sangfor/scope.ts`. Present for scope / future surface locks; **do not document as productized NMS usage** until a call site exists.

Examples (non-exhaustive; full lists live in `scope.ts`):

- `interfaces` (feeds uses `status/interfacesinfo` instead)
- `diskstatus`, `powerInfo`, `fanInfo`, `tempratureInfo`
- `linkdetects`, `netidentify/identifyservices`
- `sessiondailys`, `topusertraffics`
- `logsetting/getSyslog`
- Most DHCP/DNS/ipgroups **mutate** paths under `*MutateLocked` groups (except lease clear paths above)
- Named single-object GETs such as `dhcp4/{name}`, `dnsmappings/{uuid}` unless a reader starts calling them

## NMS edge routes that map to Sangfor (when site `edgeKind=sangfor`)

| NMS route | Typical Athena resource(s) |
| --- | --- |
| `GET /api/sites/[id]/edge` | status / adapter summary |
| `GET …/edge/health` | home-health resources |
| `GET …/edge/devices` | `arps`, `iptraffics` |
| `GET …/edge/arp` | `arps` |
| `GET …/edge/routes` | `routes/ipv4` |
| `GET …/edge/sessions` | `sessiondetails` (+ traffic helpers) |
| `GET …/edge/policies` | `securitys` |
| `GET …/edge/vpn-stats` | `getvpnstatlist` |
| `GET …/edge/alarms` | `alarm/message` |
| `GET …/edge/traffic-ips` | `iptraffics` |
| `GET …/edge/traffic-apps` | `topapptraffics` |
| `GET …/edge/session-trend` | `sessionnumbers` |
| `GET …/edge/interface-traffic` | `status/interfacesinfo`, `interfacetraffics` |
| `GET …/edge/dhcp-leases` | `dhcp4status/server`, `dhcp6*` |
| `POST …/edge/dhcp-leases/clear` | `dhcp4/lease/control`, `dhcp6/lease/{name}` |
| `GET …/edge/dhcp-servers` | `dhcp4` |
| `GET …/edge/dns-mappings` | `dnsmappings` |
| `GET …/edge/dns-map-prefixes` | `dnsmapprefix` |
| `GET …/edge/address-objects` | `ipgroups` |
| `GET|DELETE …/edge-endpoint-log` | NMS log store |
| `GET|DELETE …/sangfor-endpoint-log` | re-export of edge-endpoint-log |

Acts such as `…/edge/backup`, `…/edge/interface`, `…/edge/flow-export` are capability-gated per adapter; Sangfor-specific upstream mapping is deferred to Phase 4/6 with evidence from act modules (`ftp-export`, flow, backup runbooks).

## Counts (this lock)

| Set | Approx. count |
| --- | --- |
| Distinct invoked resource patterns | ~40 |
| Watch-catalog groups in `SANGFOR_WATCH_ENDPOINTS` | 14+ groups |
| Dedicated Sangfor provider modules under `lib/providers/sangfor/` | 20+ |

## Reference

Canonical prose: [`../sangfor-api-reference.md`](../sangfor-api-reference.md) (Phase 4). Acts detail (FTP backup, flow non-goal, DHCP clear) is documented there.

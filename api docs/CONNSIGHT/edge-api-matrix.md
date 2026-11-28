# Edge API matrix (vendor-neutral)

**Last updated:** 2026-11-27  
**Base path:** `/api/sites/{siteId}/edge/…`  
**Sources:** `lib/edge-resources.ts`, `lib/edge-act-matrix.ts`, `lib/edge-api.ts` (`siteEdgeStatusPublic`), `lib/providers/fortigate/adapter.ts`, `lib/providers/sangfor/adapter.ts`, `lib/providers/support-matrix.ts`  
**Conventions:** [conventions.md](conventions.md)

Omada is a **location controller**, not an edge NGFW. It does not implement `/api/sites/{id}/edge/*` reads; use [omada-api-reference.md](omada-api-reference.md).

Support levels in the Plan 32 matrix: **S** live evidence, **P** partial/fixture, **U** unsupported, **—** N/A. Adapter columns below use **Y** (implemented + advertised), **N** (not in `supportedEdgeResources` / no act method), **cap** (declared capability only).

---

## 1. How gating works

A resource is **advertised** on `GET /api/sites/{id}/edge` only when all are true (`canReadResource` in `lib/edge-api.ts`):

1. Adapter exposes `readEdgeResource`
2. Resource id is in `supportedEdgeResources()`
3. Adapter `hasCapability(edgeResourceCapability(id))`

A direct resource GET still checks capability then calls `readEdgeResource`; missing implementation → **501** `unsupported`; missing capability → **403** `missing_capability`.

Acts are advertised when the act’s capability is present **and** the adapter method exists (FortiGate security remediation is also allowed when `edgeKind === "fortigate"` even without a `securityRemediate` method on the adapter object).

Empty upstream rows may return `ok` with empty `results` (especially Sangfor empty-result normalization). That is not the same as unsupported.

---

## 2. Read resources

| NMS route | Capability | Page perms (any of) | Default / max page | FortiGate | Sangfor | Forti upstream | Sangfor upstream |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `GET …/edge/devices` | `topology.endpoints` | `page.devices.read`, `page.platform.backup.read`, `page.sites.read`, `page.interfaces.read` | 100 / 1000 | **Y** (S) | **Y** (P) | `monitor/user/device/query` | `arps` + `iptraffics` / `assetlist` |
| `GET …/edge/sessions` | `topology.discover` | `page.sessions.read`, `page.sites.read`, `page.investigate.read` | 50 / 200 | **Y** (S) | **Y** (P) | `monitor/firewall/session` | `sessiondetails` |
| `GET …/edge/arp` | `topology.arp` | `page.devices.read`, `page.investigate.read`, `page.topology.read`, `page.sites.read` | 100 / 1000 | **Y** (S) | **Y** (P) | `monitor/network/arp` | `arps` |
| `GET …/edge/routes` | `topology.discover` | `page.routing.read`, `page.topology.read`, `page.sites.read` | 100 / 500 | **N** | **Y** (P) | — (use `/api/fortigate` / topology feeds) | `routes/ipv4` |
| `GET …/edge/policies` | `topology.discover` | `page.sessions.read`, `page.sites.read`, `page.platform.backup.read` | 50 / 200 | **N** | **Y** (P) | — (Forti CMDB via proxy) | `securitys` |
| `GET …/edge/vpn-stats` | `metrics.vpn` | `page.vpn.read`, `page.sites.read` | 50 / 200 | **N** | **Y** (P) | — (Forti monitor VPN via proxy) | `getvpnstatlist` |
| `GET …/edge/traffic-ips` | `metrics.talkers` | `page.sessions.read`, `page.sites.read`, `page.investigate.read` | 10 / 50 | **N** (U) | **Y** (P) | — | `iptraffics` |
| `GET …/edge/traffic-apps` | `metrics.talkers` | same | 10 / 60 | **N** (U) | **Y** (P) | — | `topapptraffics` |
| `GET …/edge/session-trend` | `metrics.system` | `page.sessions.read`, `page.sites.read` | 48 / 200 | **N** | **Y** (P) | — | `sessionnumbers` |
| `GET …/edge/alarms` | `metrics.system` | `page.investigate.read`, `page.sites.read`, `page.sessions.read` | 20 / 50 | **N** | **Y** (P) | — | `alarm/message` |
| `GET …/edge/interface-traffic` | `metrics.interfaces` | `page.interfaces.read`, `page.sites.read`, `page.investigate.read` | 20 / 64 | **N** | **Y** (P) | — (Forti has `metrics.interfaces` but resource not in supported list) | `status/interfacesinfo`, `interfacetraffics` |
| `GET …/edge/dhcp-leases` | `topology.dhcp` | `page.dhcp.read`, `page.sites.read` | 50 / 200 | **N** (U) | **Y** (P) | Forti DHCP via CMDB/monitor proxy, not this catalog cap | `dhcp4status/server`, `dhcp6*` |
| `GET …/edge/dhcp-servers` | `topology.dhcp` | `page.dhcp.read`, `page.sites.read` | 50 / 200 | **N** (U) | **Y** (P) | same | `dhcp4` |
| `GET …/edge/dns-mappings` | `topology.dns` | `page.dns.read`, `page.sites.read` | 50 / 200 | **N** (U) | **Y** (P) | Forti system DNS ≠ Athena DNS Mapping | `dnsmappings` |
| `GET …/edge/dns-map-prefixes` | `topology.dns` | `page.dns.read`, `page.sites.read` | 50 / 200 | **N** (U) | **Y** (P) | same | `dnsmapprefix` |
| `GET …/edge/address-objects` | `topology.addresses` | `page.addresses.read`, `page.sites.read` | 50 / 200 | **N** (U) | **Y** (P) | Forti addr CMDB via proxy | `ipgroups` |

Query keys per resource: see `EDGE_RESOURCES` in `lib/edge-resources.ts` (`start`, `count`, plus resource-specific `q`, `mac`, `family`, `timeFilter`, …). Counts are clamped with `clampEdgeResourcePageSize`.

### Status and health

| NMS route | FortiGate | Sangfor | Notes |
| --- | --- | --- | --- |
| `GET …/edge` | Y | Y | Public edge status: `ops`, `acts`, `readRoutes`, freshness, auth |
| `GET …/edge/health` | N (no home-health reader) | **Y** | Sangfor only registered in `edge-home-health-readers.ts` |
| `GET\|DELETE …/edge-endpoint-log` | Y | Y | NMS log store |
| `GET\|DELETE …/sangfor-endpoint-log` | — | alias | Re-exports edge-endpoint-log |

---

## 3. Acts (writes)

| Act id | Capability | Adapter method | NMS route (when dedicated) | FortiGate | Sangfor |
| --- | --- | --- | --- | --- | --- |
| `config.backup` | `config.backup` | `backup` | `POST …/edge/backup` | **Y** (S) — `monitor/system/config/backup` | **N** (U) — FTP-hop non-goal until pilot |
| `config.diff` | `config.diff` | `diffConfig` | (via backup/platform flows) | **Y** | **N** |
| `config.interface_mutate` | `config.interface_mutate` | `mutateInterface` | `POST …/edge/interface` | **cap** declared; **no** adapter method (transitional Forti proxy / CMDB) | **N** (U) |
| `flow.export_config_push` | `flow.export_config_push` | `pushFlowExportConfig` | `POST …/edge/flow-export` | **cap** declared; **no** adapter method (proxy / Plan 9 path) | **N** (U) explicit non-goal |
| `dhcp.clear_leases` | `topology.dhcp` | `clearDhcpLeases` | `POST …/edge/dhcp-leases/clear` | **N** (wrong_edge 403) | **Y** (P) — Athena lease PATCH |
| `security.block_ip` | `security.block_ip` | `securityRemediate` | Threat-response / acts map | **Y** via `edgeKind===fortigate` gate (S) | **Y** (P) batch `blockip` |
| `security.block_mac` | `security.block_mac` | `securityRemediate` | same | **Y** (S) | **N** (no mac cap on Sangfor phase set) |
| `security.session_kill` | `security.session_kill` | `securityRemediate` | same | **Y** (S) | **N** |
| `security.quarantine` / `release` / `setup_blocklist` | `security.block_ip` | `securityRemediate` | same | **Y** | **Y** (P) where blockip batch covers ops |

`POST …/edge/dhcp-leases/clear` also requires `page.dhcp.write` in-route.

---

## 4. FortiGate vs Sangfor summary

```mermaid
flowchart TB
  EdgeStatus["GET /api/sites/id/edge"]
  EdgeStatus --> FG[FortiGate]
  EdgeStatus --> SF[Sangfor]
  FG --> FGReads["devices sessions arp"]
  FG --> FGActs["backup diff + security via kind gate"]
  FG --> FGProxy["Other Forti surfaces via /api/fortigate"]
  SF --> SFReads["All 16 EDGE_RESOURCE_IDS"]
  SF --> SFActs["clearDhcpLeases securityRemediate blockip"]
  SF --> SFHealth["edge/health home-health"]
```

| Concern | FortiGate | Sangfor |
| --- | --- | --- |
| Edge catalog depth | 3 resources | 16 resources |
| Preferred new UI | `/edge/devices|sessions|arp` + status | Full `/edge/*` catalog |
| Legacy / CMDB / logs | `/api/fortigate/…` (transitional) | Not applicable |
| Flow export push | Capability claimed; push via Forti tooling/proxy | Explicit non-goal |
| Home health strip | Not via edge/health reader | Athena home-health resources |

---

## 5. UI consumers (representative)

| Area | Edge resources / acts |
| --- | --- |
| Devices / investigate | `devices`, `arp`, sessions |
| Sessions / dashboard | `sessions`, `traffic-ips`, `traffic-apps`, `session-trend` |
| Routing | `routes` (Sangfor) |
| VPN | `vpn-stats` (Sangfor) |
| DHCP / DNS / Addresses pages | `dhcp-*`, `dns-*`, `address-objects` (Sangfor) |
| Alarms / security panels | `alarms`, security acts |
| Backup / interfaces / flows | `config.backup`, `config.interface_mutate`, `flow.export_config_push` |

Exact page gating: `lib/providers/page-gating-contract.ts`, `useSiteEdgeStatus` / `canRead*` helpers.

---

## 6. Related docs

| Doc | Role |
| --- | --- |
| [nms-backend-api-reference.md](nms-backend-api-reference.md) | Full route + RBAC catalog |
| [fortigate-api-reference.md](fortigate-api-reference.md) | Forti upstream + proxy |
| [sangfor-api-reference.md](sangfor-api-reference.md) | Athena upstream + edge map |
| [multi-vendor/plan-32-support-matrix-runbooks.md](../multi-vendor/plan-32-support-matrix-runbooks.md) | Support matrix narrative |

---

## 7. Counts

| Set | Count |
| --- | ---: |
| Catalog edge resource ids | 16 |
| FortiGate `supportedEdgeResources` | 3 |
| Sangfor `supportedEdgeResources` | 16 |
| Edge act ids | 11 |
| Dedicated edge route files under `sites/[id]/edge/` | 22 (+ status + logs) |

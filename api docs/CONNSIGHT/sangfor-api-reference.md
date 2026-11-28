# Sangfor Athena API reference

**Last updated:** 2026-11-27  
**Platform:** Sangfor Athena NGFW Web API as used by this NMS  
**Guide cited in code:** Athena NGFW API Documentation v8.0.107 (`documentation/sangfor docs/Sangfor Athena NGFW API Userguide.pdf`)  
**Inventory lock:** [inventory/sangfor-paths.md](inventory/sangfor-paths.md)  
**Conventions:** [conventions.md](conventions.md)

Canonical reference for Athena paths the NMS invokes, auth lifecycle, and mapping to `/api/sites/{id}/edge/…`. Multi-vendor runbooks stay under [`documentation/multi-vendor/`](../multi-vendor/).

---

## 1. URL shapes and credentials

| Field | Value |
| --- | --- |
| v1 | `https://<host>/api/v1/namespaces/{namespace}/{resource}` |
| batch | `https://<host>/api/batch/v1/namespaces/{namespace}/{resource}` |
| Default namespace | `public` |
| Credentials | `host`, `username`, `password`, optional `namespace` |
| Prerequisite | Web UI administrator with Web API enabled |
| TLS | Device HTTPS with optional site trust PEM |
| Source | `lib/providers/sangfor/client.ts`, `scope.ts`, `credential-schemas.ts` |

List query params used by readers: `_start`, `_length` (max **200**), optional `_search`, `_sortby`, `_order`, plus surface-specific filters (e.g. `timeFilter`, `topNumber`, `getIpInfo`).

---

## 2. Authentication lifecycle

| Step | Method | Path | Notes |
| --- | --- | --- | --- |
| Login | POST | `/api/v1/namespaces/{ns}/login` | Body `{ name, password }` |
| Session | — | Cookie `token=<data.loginResult.token>` | CSRF field `data.cftoken` stored on session |
| Keepalive | GET | `…/keepalive` | Idle default **10 minutes**; NMS keepalive budget = half idle (`SANGFOR_KEEPALIVE_BUDGET_MS`) |
| Logout | POST | `…/logout` | |
| Re-auth | — | Business codes **1003**, **1012** | Clear cache and re-login |
| Password expired | — | Business code **1010** | Surfaced to operators; connection/home-health handling |

Model: **session-cookie-after-login** (not a static API token like FortiGate). Session cache is in-process, keyed by `host|username|namespace`; logins are coalesced per key.

Browsers never receive Athena cookies. They call NMS edge routes; the adapter injects the device session server-side.

---

## 3. Invoked resources (productized)

Resource segments below are relative to `/api/v1/namespaces/{ns}/` unless marked **batch**.

### 3.1 Session and identity

| Method | Resource | Callers |
| --- | --- | --- |
| POST | `login` / `logout` | `client.ts` |
| GET | `keepalive` | `client.ts` |
| GET | `systemversion` | probe, feeds, metrics, home-health |
| GET | `accountpasswdpolicy` | connection test |

### 3.2 Health / home dashboard

| Method | Resource | Callers |
| --- | --- | --- |
| GET | `cpuusage`, `memoryusage`, `diskusage`, `uptimes` | metrics, home-health |
| GET | `cpuusages`, `memoryusages` | home-health trends |
| GET | `system/ha/GlobalState` | home-health |

### 3.3 Discovery and topology feeds

| Method | Resource | Callers |
| --- | --- | --- |
| GET | `status/interfacesinfo` | feeds, metrics, interface-traffic |
| GET | `lldp/neighbors` | feeds |
| GET | `arps` | feeds, edge-arp, edge-devices |
| GET | `arp` | feeds (static ARP) |
| GET | `routes/ipv4` | feeds, edge-routes |
| GET | `iptraffics` | feeds, edge-devices, traffic-ips |
| GET | `assetlist` | asset-devices |

### 3.4 Analytics and policy surfaces

| Method | Resource | Callers / edge surface |
| --- | --- | --- |
| GET | `topapptraffics` | traffic-apps |
| GET | `sessionnumbers` | session-trend |
| GET | `interfacetraffics` | interface-traffic |
| GET | `securitys` | policies |
| GET | `appcontrols/policys` | read-surfaces |
| GET | `nats` | read-surfaces |
| GET | `sessiondetails` | sessions |
| GET | `getvpnstatlist` | vpn-stats |
| GET | `alarm/message` | alarms (+ syslog reader) |
| GET | `blockip`, `blockiptime` | blockip-read |

### 3.5 DHCP, DNS, address objects

| Method | Resource | Edge route |
| --- | --- | --- |
| GET | `dhcp4` | `…/edge/dhcp-servers` |
| GET | `dhcp4status/server` | `…/edge/dhcp-leases` |
| GET | `dhcp6`, `dhcp6status/server/{name}` | `…/edge/dhcp-leases` |
| GET | `dnsmappings` | `…/edge/dns-mappings` |
| GET | `dnsmapprefix` | `…/edge/dns-map-prefixes` |
| GET | `ipgroups` | `…/edge/address-objects` |

Athena DNS Mapping / map-prefix is **not** the same as FortiGate system DNS CMDB.

### 3.6 Mutating / side channels

| Method | Family | Resource | Purpose | Source |
| --- | --- | --- | --- | --- |
| POST | batch | `blockip` | Block / quarantine | `security-act.ts` |
| POST | batch | `blockip?_method=DELETE` | Unblock | `security-act.ts` |
| POST | v1 | `ftp` | FTP import/export hop (config backup path) | `ftp-export.ts` |
| POST | v1 | `syslog` | Syslog configuration push | `syslog.ts` |
| PATCH | v1 | `dhcp4/lease/control` | Clear IPv4 leases | `clear-dhcp-leases.ts` |
| PATCH | v1 | `dhcp6/lease/{name}` | Clear IPv6 leases | `clear-dhcp-leases.ts` |

#### Flow export config push — explicit non-goal

Athena guide v8.0.107 has **no** NetFlow/IPFIX/sFlow export-config REST paths. NMS does **not** push exporter settings onto Sangfor (`SANGFOR_FLOW_EXPORT_PUSH_NON_GOAL` in `flow.ts`). Operators configure export on the appliance and map exporter IP → site for collector ingest. Runbook: [`sangfor-athena-flow-ingest-runbook.md`](../multi-vendor/sangfor-athena-flow-ingest-runbook.md).

---

## 4. Watch-catalog only (not productized)

`SANGFOR_WATCH_ENDPOINTS` in `lib/providers/sangfor/scope.ts` lists additional paths for scope locks and future work. **Do not treat as NMS-supported usage** until an invoked call site exists.

Examples:

| Category | Examples |
| --- | --- |
| Alternate interface list | `interfaces` (feeds uses `status/interfacesinfo`) |
| Hardware sensors | `diskstatus`, `powerInfo`, `fanInfo`, `tempratureInfo` |
| Extra discovery | `linkdetects`, `netidentify/identifyservices` |
| Extra ranking | `sessiondailys`, `topusertraffics` |
| Syslog read alternate | `logsetting/getSyslog` |
| Mutate-locked DHCP/DNS/ipgroups | Batch/object CRUD beyond lease clear |
| Named object GETs | `dhcp4/{name}`, `dnsmappings/{uuid}`, etc. |

Full group lists: `scope.ts` (`identity`, `health`, `interfaces`, `discovery`, `sessionsTraffic`, `policiesRead`, `events`, `homeHealth`, `sessionRanking`, `trafficRanking`, `alarmsRead`, `dhcpRead`, `dhcpMutateLocked`, `dnsMappingRead`, `dnsMappingMutateLocked`, `addressObjectsRead`, `addressObjectsMutateLocked`).

---

## 5. NMS edge mapping (`edgeKind=sangfor`)

Browser → NMS (session + site scope + page/capability gates) → Sangfor adapter → Athena.

| NMS route | Methods | Typical Athena resource(s) | Mutability |
| --- | --- | --- | --- |
| `/api/sites/{id}/edge` | GET | Adapter / edge status summary | read |
| `…/edge/health` | GET | home-health set (§3.2) | read |
| `…/edge/devices` | GET | `arps`, `iptraffics` | read |
| `…/edge/arp` | GET | `arps` | read |
| `…/edge/routes` | GET | `routes/ipv4` | read |
| `…/edge/sessions` | GET | `sessiondetails` (+ traffic helpers) | read |
| `…/edge/policies` | GET | `securitys` | read |
| `…/edge/vpn-stats` | GET | `getvpnstatlist` | read |
| `…/edge/alarms` | GET | `alarm/message` | read |
| `…/edge/traffic-ips` | GET | `iptraffics` | read |
| `…/edge/traffic-apps` | GET | `topapptraffics` | read |
| `…/edge/session-trend` | GET | `sessionnumbers` | read |
| `…/edge/interface-traffic` | GET | `status/interfacesinfo`, `interfacetraffics` | read |
| `…/edge/dhcp-leases` | GET | `dhcp4status/server`, `dhcp6*` | read |
| `…/edge/dhcp-leases/clear` | POST | `dhcp4/lease/control`, `dhcp6/lease/{name}` | write (`page.dhcp.write` + act `dhcp.clear_leases`; FortiGate returns wrong-edge) |
| `…/edge/dhcp-servers` | GET | `dhcp4` | read |
| `…/edge/dns-mappings` | GET | `dnsmappings` | read |
| `…/edge/dns-map-prefixes` | GET | `dnsmapprefix` | read |
| `…/edge/address-objects` | GET | `ipgroups` | read |
| `…/edge/backup` | POST | Capability-gated; Sangfor path uses FTP export side channel when implemented | write / capability-gated |
| `…/edge/interface` | POST | Capability-gated interface mutate | write / capability-gated |
| `…/edge/flow-export` | POST | Not supported for Sangfor push (non-goal above) | capability-gated / fail closed |
| `…/edge-endpoint-log` | GET, DELETE | NMS response log store | read / admin clear |
| `…/sangfor-endpoint-log` | GET, DELETE | Re-export of edge-endpoint-log | same |

Empty Athena result codes may be normalized to empty lists (`isSangforEmptyResult`) rather than hard failures on some surfaces.

Cross-vendor matrix (FortiGate vs Sangfor per edge resource): [`edge-api-matrix.md`](edge-api-matrix.md).

---

## 6. Primary modules

| Module | Role |
| --- | --- |
| `lib/providers/sangfor/client.ts` | Transport, login/session cache, `sangforRequest` |
| `lib/providers/sangfor/scope.ts` | Auth constants, watch catalog, guide refs |
| `lib/providers/sangfor/adapter.ts` | Site provider `kind=sangfor` |
| `lib/providers/sangfor/feeds.ts` / `metrics.ts` / `home-health.ts` | Collect / health |
| `lib/providers/sangfor/edge-*.ts` | Edge read surfaces |
| `lib/providers/sangfor/read-surfaces.ts` | Policies / sessions / VPN / NAT / app policies |
| `lib/providers/sangfor/security-act.ts` | Batch blockip acts |
| `lib/providers/sangfor/clear-dhcp-leases.ts` | Lease clear |
| `lib/providers/sangfor/ftp-export.ts` / `syslog.ts` / `flow.ts` | Side channels / non-goals |

---

## 7. Related runbooks

| Doc | Topic |
| --- | --- |
| [sangfor-athena-auth-lifecycle-runbook.md](../multi-vendor/sangfor-athena-auth-lifecycle-runbook.md) | Auth ops |
| [sangfor-athena-config-backup-runbook.md](../multi-vendor/sangfor-athena-config-backup-runbook.md) | Backup / FTP |
| [sangfor-athena-flow-ingest-runbook.md](../multi-vendor/sangfor-athena-flow-ingest-runbook.md) | Flow ingest (no push) |
| [sangfor-athena-syslog-runbook.md](../multi-vendor/sangfor-athena-syslog-runbook.md) | Syslog |
| Evidence locks under `documentation/multi-vendor/evidence/` | Phase / DHCP / DNS / addresses |

---

## 8. Counts

| Set | Approx. |
| --- | --- |
| Distinct invoked resource patterns | ~40 |
| Watch-catalog groups | 14+ |
| Edge routes with Sangfor mapping | 20+ |

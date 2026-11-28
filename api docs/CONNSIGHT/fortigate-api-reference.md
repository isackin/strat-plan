# FortiGate API reference

**Last updated:** 2026-11-27 (Appendix A complete path index)  
**Platform:** FortiOS `/api/v2/…` as used by this NMS (7.4-oriented paths)  
**Inventory lock:** [inventory/fortigate-paths.md](inventory/fortigate-paths.md)  
**Conventions:** [conventions.md](conventions.md)

This is the canonical FortiGate path and proxy reference for developers. TOR compliance narrative that still lives under [`documentation/fortigate/fortigate-nms-api-reference.md`](../fortigate/fortigate-nms-api-reference.md) is historical; prefer this document for current paths and NMS behavior.

---

## 1. Device base URL and authentication

| Field | Value |
| --- | --- |
| Device URL | `https://<fortigate-host>/api/v2/<path>` |
| Auth | **Bearer** — `Authorization: Bearer <api-token>` |
| Token source | FortiGate REST API admin token (stored per site; never sent to the browser) |
| VDOM | Query `vdom=<site.vdom>` forced by `fortiTargetUrl` |
| TLS | Device HTTPS with optional site trust PEM ∪ host CA file |
| Source | `lib/fortigate-client.ts` |

### Query parameters commonly forwarded

| Param | Purpose |
| --- | --- |
| `vdom` | Set from site config (client `siteId` / legacy `vdom` query is stripped before upstream) |
| `filter` | FortiOS filter expressions (repeatable) |
| `select` / `format` | Field projection when used by callers |
| `start` / `count` | Pagination for many monitor/CMDB lists |
| `rows` | Log APIs; proxy remaps legacy `count` → `rows` for `log/*` |

`access_token` in the query string is **stripped** before the device call. Auth is header-only.

---

## 2. NMS proxy contract

| Field | Value |
| --- | --- |
| Path | `/api/fortigate/<path>` |
| Methods | GET, POST, PUT, PATCH, DELETE |
| Auth | NMS **Session** + **CSRF** (mutating) via `withTenantActor` |
| Tenant | **NMS-tenant** + **site-scoped** (`siteId` query or `nms_site` cookie) |
| Edge kind | Site must be `edgeKind=fortigate`; otherwise `403` `EDGE_KIND_MISMATCH` |
| Source | `app/api/fortigate/[[...path]]/route.ts` |
| Client helper | `fortiUrl()` in `lib/api.ts` (transitional; prefer `edgeUrl()` for new vendor-agnostic UI) |

### Proxy mode (`NMS_FORTIGATE_PROXY_MODE`)

| Mode | Behavior |
| --- | --- |
| `full` (default) | Reads and writes allowed (subject to capability gates below) |
| `read-only` | Mutating methods → `403` `fortigate_proxy_read_only` |
| `off` | All proxy traffic → `410` `fortigate_proxy_off`; use `/api/sites/{siteId}/edge/…` |

Source: `lib/api-surface-flags.ts`.

Deprecation headers on mutating proxy responses (and when mode blocks):

- `Deprecation: true`
- `Link: </api/sites/{siteId}/edge>; rel="successor-version"`

### Request shaping in the proxy

1. Apply **legacy path aliases** (see §5).
2. For `log/*`, remap `count` → `rows` when `rows` is absent.
3. For traffic/event log paths, append `filter=subtype=="…"` when subtype is encoded in the path and no subtype filter was supplied.
4. Build upstream URL with site `vdom`; drop `siteId` and `access_token`.
5. Inject Bearer token server-side; queue/cache GETs via `fortigateRequests`.

### Write / capability gates (proxy)

| Gate | When | Failure |
| --- | --- | --- |
| Flow export config push | NetFlow/IPFIX-related config write | `403` without `flow.export_config_push` |
| Security remediation | Ban / quarantine address-style writes | `403` without matching `security.*` capability; audited |
| Interface CMDB mutate | Interface config mutations | `403` without `config.interface_mutate`; audited |

Sources: `lib/providers/flow-capabilities.ts`, `lib/security-response-policy.ts`, `lib/config-ops-policy.ts`.

### Typical proxy errors

| Status | Meaning |
| --- | --- |
| 400 | Missing `siteId` / site selection |
| 403 | Edge kind mismatch, read-only mode, or capability gate |
| 404 | Site not accessible to actor |
| 410 | Proxy mode `off` |
| 502 | Upstream non-JSON, TLS/transport failure, or Forti semantic error remapped |

---

## 3. Endpoint catalog (NMS-used paths)

Paths are relative to `/api/v2/`. Catalog keys live in `lib/api.ts`. Full key↔path table: [inventory/fortigate-paths.md](inventory/fortigate-paths.md).

### 3.1 Topology and discovery

| Purpose | Method | Path | Notes |
| --- | --- | --- | --- |
| LLDP neighbors | GET | `monitor/network/lldp/neighbors` | Alias from `monitor/network/lldp` |
| ARP | GET | `monitor/network/arp` | Edge `…/edge/arp` |
| IPv6 neighbors | GET | `monitor/network/ipv6-neighbor` | |
| IPv4 routes | GET | `monitor/router/ipv4` | |
| Route lookup | GET | `monitor/router/lookup` | |
| BGP neighbors | GET | `monitor/router/bgp/neighbors` | |
| Connected devices | GET | `monitor/user/device/query` | Edge `…/edge/devices` |
| Interfaces (CMDB) | GET | `cmdb/system/interface` | |
| Interface status | GET | `monitor/system/interface` | |
| Virtual / switch interface | GET | `cmdb/system/virtual-switch`, `cmdb/system/switch-interface` | |
| Managed switch / AP | GET | `monitor/switch-controller/managed-switch`, `…/status`, `monitor/wifi/managed_ap` | Metric poller |

### 3.2 Health, performance, traffic

| Purpose | Method | Path | Notes |
| --- | --- | --- | --- |
| System status | GET | `monitor/system/status` | Connection test / poller |
| Resource usage | GET | `monitor/system/resource/usage` | |
| HA status | GET | `monitor/system/ha-status` | |
| Interface traffic history | GET | `monitor/system/traffic-history/interface` | |
| Transceivers | GET | `monitor/system/interface/transceivers` | |
| SD-WAN health / members | GET | `monitor/virtual-wan/health-check`, `monitor/virtual-wan/members` | |
| Firewall sessions | GET | `monitor/firewall/session` | Edge `…/edge/sessions` |
| User firewall sessions | GET | `monitor/user/firewall` | |
| FortiView stats | GET | `monitor/fortiview/statistics`, `…/realtime-statistics`, `…/historical-statistics` | |
| Wi-Fi clients | GET | `monitor/wifi/client` | |

### 3.3 Security, VPN, remediation

| Purpose | Method | Path | Notes |
| --- | --- | --- | --- |
| IPS performance | GET | `monitor/ips/session/performance` | Replaces `monitor/ips/stats` |
| IPS anomaly | GET | `monitor/ips/anomaly` | |
| Banned users list | GET | `monitor/user/banned` | |
| Ban / clear ban | POST | `monitor/user/banned/add_users`, `…/clear_users` | Threat response; capability-gated via proxy when written that way |
| Address / addrgrp / policy | GET/POST/PUT/DELETE | `cmdb/firewall/address`, `address6`, `addrgrp`, `policy` (+ name/id suffixes) | Threat response |
| DHCP revoke | POST | `monitor/system/dhcp/revoke` | |
| IPsec / SSL VPN monitor | GET | `monitor/vpn/ipsec`, `monitor/vpn/ssl`, `monitor/vpn/ssl/stats` | |
| Tunnel up / down | POST | `monitor/vpn/ipsec/tunnel_up`, `…/tunnel_down` | Security controls |
| SSL VPN session delete | POST | `monitor/vpn/ssl/delete` | |
| VPN CMDB | GET | `cmdb/vpn.ssl/settings`, `cmdb/vpn.ipsec/phase1-interface`, `phase2-interface` | |
| Profiles / DoS / sensors | GET | `cmdb/ips/sensor`, `antivirus/profile`, `webfilter/profile`, `application/list`, `firewall/DoS-policy` | |

### 3.4 Network services and logging config

| Purpose | Method | Path |
| --- | --- | --- |
| DHCP servers / leases | GET | `cmdb/system.dhcp/server`, `monitor/system/dhcp` |
| DNS | GET | `cmdb/system/dns`, `cmdb/system/vdom-dns` |
| Static routes | GET | `cmdb/router/static` |
| Syslog / log settings | GET | `cmdb/log.syslogd/setting` (+2/3/4), `cmdb/log.disk/setting`, `cmdb/log.memory/setting`, FortiGuard / FortiAnalyzer settings |
| NetFlow / sFlow / flow tracking | GET/PUT as gated | `cmdb/system/netflow`, `vdom-netflow`, `sflow`, `cmdb/switch-controller/flow-tracking` |
| VDOMs / admins / settings | GET | `cmdb/system/vdom`, `admin`, `accprofile`, `settings`, `global` |
| Config backup | GET (text) | `monitor/system/config/backup` | Via `lib/backup-fortigate.ts` / edge backup — not only the catch-all |

### 3.5 Logs (FortiOS 7.4 categories)

| Purpose | Path family |
| --- | --- |
| Traffic | `log/disk/traffic/forward`, `log/disk/traffic/local` |
| Events | `log/disk/event/system`, `user`, `vpn`, `router` |
| Security categories | `log/disk/ips`, `virus`, `webfilter`, `app-ctrl`, `dlp`, `anomaly` (+ `log/memory/…` counterparts) |
| FortiView sources | `log/fortiview/sources` |
| Log device state | `monitor/log/device/state` |

Do **not** use `log/{disk|memory}/security/{category}` as the primary path; the proxy remaps those legacy URLs (§5).

---

## 4. Preferred edge routes (FortiGate-backed)

Prefer these for new UI instead of `/api/fortigate/…` when the resource exists:

| NMS edge route | Typical Forti upstream |
| --- | --- |
| `GET /api/sites/{id}/edge/devices` | `monitor/user/device/query` |
| `GET /api/sites/{id}/edge/arp` | `monitor/network/arp` |
| `GET /api/sites/{id}/edge/sessions` | `monitor/firewall/session` |
| `POST /api/sites/{id}/edge/backup` | `monitor/system/config/backup` (adapter path) |
| Other `…/edge/*` | Capability-dependent; see Phase 6 matrix |

Sources: `lib/providers/fortigate/edge-*.ts`, `lib/api.ts` `edgeUrl()`.

Dedicated NMS routes that also call FortiGate without the catch-all include `/api/metrics`, `/api/topology`, `/api/threat-response`, `/api/platform/backups` (device mode), `/api/sites/test`.

---

## 5. Legacy aliases (proxy remaps)

| Incoming path | Upstream path |
| --- | --- |
| `monitor/network/lldp` | `monitor/network/lldp/neighbors` |
| `monitor/ips/stats` | `monitor/ips/session/performance` |
| `log/disk/security/ips` | `log/disk/ips` |
| `log/memory/security/ips` | `log/memory/ips` |
| `log/disk/security/virus` | `log/disk/virus` |
| `log/memory/security/virus` | `log/memory/virus` |
| `log/disk/security/webfilter` | `log/disk/webfilter` |
| `log/memory/security/webfilter` | `log/memory/webfilter` |
| `log/disk/security/application` | `log/disk/app-ctrl` |
| `log/memory/security/application` | `log/memory/app-ctrl` |
| `log/disk/security/attack` | `log/disk/ips` |
| `log/memory/security/attack` | `log/memory/ips` |
| `log/disk/security/anomaly` | `log/disk/anomaly` |
| `log/memory/security/anomaly` | `log/memory/anomaly` |
| `log/disk/security/dlp` | `log/disk/dlp` |
| `log/memory/security/dlp` | `log/memory/dlp` |
| `log/disk/security/botnet` | `log/disk/ips` |
| `log/memory/security/botnet` | `log/memory/ips` |

---

## 6. Primary source modules

| Module | Role |
| --- | --- |
| `lib/api.ts` | Path catalog, `fortiUrl`, `edgeUrl` |
| `lib/fortigate-client.ts` | Device HTTPS client |
| `lib/fortigate-requests.ts` | Per-appliance queue / coalesce / short cache |
| `app/api/fortigate/[[...path]]/route.ts` | Catch-all proxy |
| `lib/providers/fortigate/` | Adapter, collect, edge readers |
| `lib/worker/metric-poller.ts` | Periodic monitor polls |
| `lib/threat-response.ts` / `lib/security-controls.ts` / `lib/backup-fortigate.ts` | Writes and backup |

---

## 7. Counts

| Set | Count |
| --- | --- |
| `api` catalog keys | 90 |
| Distinct catalog path values | 88 |
| Extra call-site paths (inventory) | 12+ |
| Proxy legacy aliases | 18 |

---

## Appendix A — Complete `lib/api.ts` path index

Exhaustive unique paths from the catalog object (88 paths, 90 keys). Extra call-site-only paths remain in [inventory/fortigate-paths.md](inventory/fortigate-paths.md).

| Catalog key(s) | Path |
| --- | --- |
| `antivirusProfiles` | `cmdb/antivirus/profile` |
| `applicationProfiles` | `cmdb/application/list` |
| `applicationNames` | `cmdb/application/name` |
| `addresses` | `cmdb/firewall/address` |
| `addressGroups` | `cmdb/firewall/addrgrp` |
| `dosPolicies` | `cmdb/firewall/DoS-policy` |
| `firewallPolicy` | `cmdb/firewall/policy` |
| `ipsSensors` | `cmdb/ips/sensor` |
| `logDiskSetting` | `cmdb/log.disk/setting` |
| `logFortianalyzerSetting` | `cmdb/log.fortianalyzer/setting` |
| `logFortiguardSetting` | `cmdb/log.fortiguard/setting` |
| `logMemorySetting` | `cmdb/log.memory/setting` |
| `syslogSetting` | `cmdb/log.syslogd/setting` |
| `syslogSetting2` | `cmdb/log.syslogd2/setting` |
| `syslogSetting3` | `cmdb/log.syslogd3/setting` |
| `syslogSetting4` | `cmdb/log.syslogd4/setting` |
| `staticRoutes` | `cmdb/router/static` |
| `flowTracking` | `cmdb/switch-controller/flow-tracking` |
| `dhcpServers` | `cmdb/system.dhcp/server` |
| `accprofile` | `cmdb/system/accprofile` |
| `admins` | `cmdb/system/admin` |
| `dns` | `cmdb/system/dns` |
| `systemGlobal` | `cmdb/system/global` |
| `interfaces` | `cmdb/system/interface` |
| `netflow` | `cmdb/system/netflow` |
| `systemSettings` | `cmdb/system/settings` |
| `sflow` | `cmdb/system/sflow` |
| `switchInterfaces` | `cmdb/system/switch-interface` |
| `vdoms` | `cmdb/system/vdom` |
| `vdomDns` | `cmdb/system/vdom-dns` |
| `vdomNetflow` | `cmdb/system/vdom-netflow` |
| `virtualSwitch` | `cmdb/system/virtual-switch` |
| `ipsecPhase1Interface` | `cmdb/vpn.ipsec/phase1-interface` |
| `ipsecPhase2Interface` | `cmdb/vpn.ipsec/phase2-interface` |
| `sslVpnSettings` | `cmdb/vpn.ssl/settings` |
| `webfilterProfiles` | `cmdb/webfilter/profile` |
| `anomalyLogs` | `log/disk/anomaly` |
| `applicationLogs` | `log/disk/app-ctrl` |
| `dlpLogs` | `log/disk/dlp` |
| `routerEvents` | `log/disk/event/router` |
| `systemEvents` | `log/disk/event/system` |
| `userEvents` | `log/disk/event/user` |
| `vpnEvents` | `log/disk/event/vpn` |
| `ipsLogs`, `attackLogs`, `botnetLogs` | `log/disk/ips` |
| `forwardTraffic` | `log/disk/traffic/forward` |
| `localTraffic` | `log/disk/traffic/local` |
| `virusLogs` | `log/disk/virus` |
| `webfilterLogs` | `log/disk/webfilter` |
| `fortiViewSources` | `log/fortiview/sources` |
| `anomalyMemoryLogs` | `log/memory/anomaly` |
| `applicationMemoryLogs` | `log/memory/app-ctrl` |
| `dlpMemoryLogs` | `log/memory/dlp` |
| `vpnMemoryEvents` | `log/memory/event/vpn` |
| `ipsMemoryLogs` | `log/memory/ips` |
| `virusMemoryLogs` | `log/memory/virus` |
| `webfilterMemoryLogs` | `log/memory/webfilter` |
| `firewallSessions` | `monitor/firewall/session` |
| `threatHistorical` | `monitor/fortiview/historical-statistics` |
| `threatRealtime` | `monitor/fortiview/realtime-statistics` |
| `threat` | `monitor/fortiview/statistics` |
| `ipsAnomaly` | `monitor/ips/anomaly` |
| `ipsStats` | `monitor/ips/session/performance` |
| `logDeviceState` | `monitor/log/device/state` |
| `arp` | `monitor/network/arp` |
| `ipv6Neighbors` | `monitor/network/ipv6-neighbor` |
| `lldp` | `monitor/network/lldp/neighbors` |
| `bgpNeighbors` | `monitor/router/bgp/neighbors` |
| `ipv4Routes` | `monitor/router/ipv4` |
| `routeLookup` | `monitor/router/lookup` |
| `fortiSwitchClients` | `monitor/switch-controller/managed-switch` |
| `managedSwitchStatus` | `monitor/switch-controller/managed-switch/status` |
| `dhcpLeases` | `monitor/system/dhcp` |
| `haStatus` | `monitor/system/ha-status` |
| `interfaceStatus` | `monitor/system/interface` |
| `transceivers` | `monitor/system/interface/transceivers` |
| `resourceUsage` | `monitor/system/resource/usage` |
| `systemStatus` | `monitor/system/status` |
| `trafficHistory` | `monitor/system/traffic-history/interface` |
| `bannedUsers` | `monitor/user/banned` |
| `connectedDevices` | `monitor/user/device/query` |
| `userSessions` | `monitor/user/firewall` |
| `sdwanHealth` | `monitor/virtual-wan/health-check` |
| `sdwanMembers` | `monitor/virtual-wan/members` |
| `ipsec` | `monitor/vpn/ipsec` |
| `sslVpn` | `monitor/vpn/ssl` |
| `sslVpnStats` | `monitor/vpn/ssl/stats` |
| `wifiClients` | `monitor/wifi/client` |
| `managedAp` | `monitor/wifi/managed_ap` |

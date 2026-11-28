# FortiGate path inventory (Phase 0 lock)

**Locked:** 2026-11-27  
**Scope:** Paths the NMS names or calls against FortiOS `/api/v2/{path}`.  
**Not a claim:** Every FortiOS path exists or is intentionally exposed; catch-all proxy may forward additional allowed segments.

## Auth (device)

| Item | Value | Source |
| --- | --- | --- |
| Device URL | `{host}/api/v2/{path}` | `lib/fortigate-client.ts` |
| Header | `Authorization: Bearer {token}` | `lib/fortigate-client.ts` |
| VDOM | Query `vdom` from site config | `lib/fortigate-client.ts`, `lib/api.ts` `fortiUrl` |
| NMS proxy | `/api/fortigate/{path}?siteId=…` | `app/api/fortigate/[[...path]]/route.ts` |

## Catalog keys (`lib/api.ts`)

Unique path strings from the `api` object (aliases that share a path are listed once in the grouped tables below).

### CMDB

| Key(s) | Path |
| --- | --- |
| `vdoms` | `cmdb/system/vdom` |
| `interfaces` | `cmdb/system/interface` |
| `virtualSwitch` | `cmdb/system/virtual-switch` |
| `switchInterfaces` | `cmdb/system/switch-interface` |
| `addresses` | `cmdb/firewall/address` |
| `addressGroups` | `cmdb/firewall/addrgrp` |
| `firewallPolicy` | `cmdb/firewall/policy` |
| `ipsSensors` | `cmdb/ips/sensor` |
| `antivirusProfiles` | `cmdb/antivirus/profile` |
| `webfilterProfiles` | `cmdb/webfilter/profile` |
| `applicationProfiles` | `cmdb/application/list` |
| `applicationNames` | `cmdb/application/name` |
| `dosPolicies` | `cmdb/firewall/DoS-policy` |
| `admins` | `cmdb/system/admin` |
| `accprofile` | `cmdb/system/accprofile` |
| `dhcpServers` | `cmdb/system.dhcp/server` |
| `staticRoutes` | `cmdb/router/static` |
| `dns` | `cmdb/system/dns` |
| `vdomDns` | `cmdb/system/vdom-dns` |
| `syslogSetting` | `cmdb/log.syslogd/setting` |
| `syslogSetting2` | `cmdb/log.syslogd2/setting` |
| `syslogSetting3` | `cmdb/log.syslogd3/setting` |
| `syslogSetting4` | `cmdb/log.syslogd4/setting` |
| `logDiskSetting` | `cmdb/log.disk/setting` |
| `logMemorySetting` | `cmdb/log.memory/setting` |
| `logFortiguardSetting` | `cmdb/log.fortiguard/setting` |
| `logFortianalyzerSetting` | `cmdb/log.fortianalyzer/setting` |
| `netflow` | `cmdb/system/netflow` |
| `vdomNetflow` | `cmdb/system/vdom-netflow` |
| `sflow` | `cmdb/system/sflow` |
| `flowTracking` | `cmdb/switch-controller/flow-tracking` |
| `sslVpnSettings` | `cmdb/vpn.ssl/settings` |
| `ipsecPhase1Interface` | `cmdb/vpn.ipsec/phase1-interface` |
| `ipsecPhase2Interface` | `cmdb/vpn.ipsec/phase2-interface` |
| `systemSettings` | `cmdb/system/settings` |
| `systemGlobal` | `cmdb/system/global` |

### Monitor

| Key(s) | Path |
| --- | --- |
| `resourceUsage` | `monitor/system/resource/usage` |
| `trafficHistory` | `monitor/system/traffic-history/interface` |
| `systemStatus` | `monitor/system/status` |
| `dhcpLeases` | `monitor/system/dhcp` |
| `interfaceStatus` | `monitor/system/interface` |
| `haStatus` | `monitor/system/ha-status` |
| `transceivers` | `monitor/system/interface/transceivers` |
| `lldp` | `monitor/network/lldp/neighbors` |
| `arp` | `monitor/network/arp` |
| `ipv6Neighbors` | `monitor/network/ipv6-neighbor` |
| `ipv4Routes` | `monitor/router/ipv4` |
| `routeLookup` | `monitor/router/lookup` |
| `bgpNeighbors` | `monitor/router/bgp/neighbors` |
| `managedAp` | `monitor/wifi/managed_ap` |
| `wifiClients` | `monitor/wifi/client` |
| `fortiSwitchClients` | `monitor/switch-controller/managed-switch` |
| `managedSwitchStatus` | `monitor/switch-controller/managed-switch/status` |
| `sdwanHealth` | `monitor/virtual-wan/health-check` |
| `sdwanMembers` | `monitor/virtual-wan/members` |
| `connectedDevices` | `monitor/user/device/query` |
| `userSessions` | `monitor/user/firewall` |
| `bannedUsers` | `monitor/user/banned` |
| `firewallSessions` | `monitor/firewall/session` |
| `ipsStats` | `monitor/ips/session/performance` |
| `ipsAnomaly` | `monitor/ips/anomaly` |
| `logDeviceState` | `monitor/log/device/state` |
| `ipsec` | `monitor/vpn/ipsec` |
| `sslVpn` | `monitor/vpn/ssl` |
| `sslVpnStats` | `monitor/vpn/ssl/stats` |
| `threat` | `monitor/fortiview/statistics` |
| `threatRealtime` | `monitor/fortiview/realtime-statistics` |
| `threatHistorical` | `monitor/fortiview/historical-statistics` |

### Log

| Key(s) | Path |
| --- | --- |
| `forwardTraffic` | `log/disk/traffic/forward` |
| `localTraffic` | `log/disk/traffic/local` |
| `systemEvents` | `log/disk/event/system` |
| `userEvents` | `log/disk/event/user` |
| `vpnEvents` | `log/disk/event/vpn` |
| `routerEvents` | `log/disk/event/router` |
| `ipsLogs`, `attackLogs`, `botnetLogs` | `log/disk/ips` |
| `virusLogs` | `log/disk/virus` |
| `webfilterLogs` | `log/disk/webfilter` |
| `applicationLogs` | `log/disk/app-ctrl` |
| `dlpLogs` | `log/disk/dlp` |
| `anomalyLogs` | `log/disk/anomaly` |
| `ipsMemoryLogs` | `log/memory/ips` |
| `virusMemoryLogs` | `log/memory/virus` |
| `anomalyMemoryLogs` | `log/memory/anomaly` |
| `webfilterMemoryLogs` | `log/memory/webfilter` |
| `applicationMemoryLogs` | `log/memory/app-ctrl` |
| `dlpMemoryLogs` | `log/memory/dlp` |
| `vpnMemoryEvents` | `log/memory/event/vpn` |
| `fortiViewSources` | `log/fortiview/sources` |

## Extra paths used outside `lib/api.ts` keys

| Path | Method(s) seen | Source |
| --- | --- | --- |
| `monitor/system/config/backup` | GET (text) | `lib/backup-fortigate.ts` |
| `monitor/system/dhcp/revoke` | POST | `lib/threat-response.ts`, permission maps |
| `monitor/user/banned/add_users` | POST | `lib/threat-response.ts` |
| `monitor/user/banned/clear_users` | POST | `lib/threat-response.ts` |
| `cmdb/firewall/address6` (+ `/{name}`) | GET/POST/PUT/DELETE | `lib/threat-response.ts`, `lib/security-response-policy.ts` |
| `cmdb/firewall/address/{name}` | via address writes | `lib/threat-response.ts` |
| `cmdb/firewall/addrgrp/{name}` | GET/PUT/POST | `lib/threat-response.ts` |
| `cmdb/firewall/policy/{id}` | GET/PUT/POST/DELETE | `lib/threat-response.ts` |
| `monitor/vpn/ipsec/tunnel_up` | POST | `lib/security-controls.ts`, `lib/endpoint-permissions.ts` |
| `monitor/vpn/ipsec/tunnel_down` | POST | `lib/security-controls.ts`, `lib/endpoint-permissions.ts` |
| `monitor/vpn/ssl/delete` | POST | `lib/security-controls.ts`, `lib/endpoint-permissions.ts` |
| `cmdb/log.memory/filter` | allowlisted | `lib/endpoint-permissions.ts` |
| `cmdb/system/interface/{name}` | via `fortiUrl` suffix | UI / CMDB gates |

## Legacy / alias paths (proxy or permissions; not current `api` keys)

| Path | Note | Source |
| --- | --- | --- |
| `monitor/network/lldp` | Legacy alias; catalog uses `…/lldp/neighbors` | `lib/endpoint-permissions.ts` |
| `monitor/ips/stats` | FortiOS 7.4 replaced by `monitor/ips/session/performance` | `lib/api.ts` comment, `lib/endpoint-permissions.ts` |
| `log/{disk\|memory}/security/{…}` | Proxy remaps to FortiOS 7.4 categories | `app/api/fortigate/[[...path]]/route.ts` |

## Primary call-site modules

| Module | Role |
| --- | --- |
| `lib/fortigate-client.ts` | HTTPS client |
| `lib/fortigate-requests.ts` | Queue / coalesce / cache |
| `lib/api.ts` | Path catalog + `fortiUrl` / `edgeUrl` |
| `lib/providers/fortigate/` | Adapter, collect, edge resources |
| `lib/worker/metric-poller.ts` | Periodic monitor polls |
| `lib/topology-discovery.ts` | Discovery feeds |
| `lib/threat-response.ts` | Ban / policy / DHCP revoke |
| `lib/backup-fortigate.ts` | Config backup |
| `lib/security-controls.ts` | VPN tunnel acts |
| `app/api/fortigate/[[...path]]/route.ts` | Catch-all NMS proxy |

## Counts (this lock)

| Set | Count |
| --- | --- |
| `api` object keys | 90 |
| Distinct `api` path values | 88 (shared-path aliases collapse 2) |
| Extra call-site paths not in `api` keys | 12+ (listed above) |
| NMS proxy route files | 1 catch-all |

## Reference

Canonical prose: [`../fortigate-api-reference.md`](../fortigate-api-reference.md) (Phase 2).

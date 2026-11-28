# NMS backend API reference

**Last updated:** 2026-11-27  
**Inventory lock:** [inventory/nms-routes.md](inventory/nms-routes.md) (`108` handlers)  
**Conventions:** [conventions.md](conventions.md)  
**Permission sources:** `lib/endpoint-permissions.ts` (legacy), `lib/permissions.ts` `pageEndpointPermissions` (preferred page.*), `lib/nms-api-paths.ts` (tenant class)

This is the catalog of the system's own HTTP API (`app/api/**/route.ts`). Vendor upstream details: [fortigate-api-reference.md](fortigate-api-reference.md), [omada-api-reference.md](omada-api-reference.md), [sangfor-api-reference.md](sangfor-api-reference.md). Edge capability matrix: [edge-api-matrix.md](edge-api-matrix.md).

---

## Auth and tenancy model

| Concept | Behavior |
| --- | --- |
| Session | Cookie auth via `requireAuth` / `withTenantActor` (`lib/auth.ts`) |
| CSRF | Non-GET/HEAD/OPTIONS must pass `assertSameOrigin` |
| Control-plane | Prefixes in `CONTROL_PLANE_API_PREFIXES` — safe for unbound SuperAdmin control-plane sessions |
| NMS-tenant | Any other `/api/*` — requires bound NMS client (fail closed) |
| Site scope | Many tenant handlers call `requireActorSite` / `assertActorSiteAccess` |
| Legacy permission | `endpointPermission(method, path)` — `null` = authenticated identity only; `undefined` = deny |
| Page permission | `pageEndpointPermissions` maps routes to `page.*.read|write` (preferred for UI/RBAC pages) |

### Auth class legend (this document)

| Class | Meaning |
| --- | --- |
| public / special | No NMS session, or webhook/OAuth/invite token pattern |
| session (identity) | Signed-in user; legacy permission `null` |
| session (identity or scoped) | Signed-in; may be pre-client-bind (billing) or null permission |
| session + permission | Signed-in + legacy and/or page permission check |

---

## Preferred page.* notes (edge + selected)

| Path pattern | Preferred page permissions (read) |
| --- | --- |
| `…/edge/devices` | `page.devices.read`, `page.platform.backup.read`, `page.sites.read`, `page.interfaces.read` |
| `…/edge/sessions` | `page.sessions.read`, `page.sites.read`, `page.investigate.read` |
| `…/edge/arp` | `page.devices.read`, `page.investigate.read`, `page.topology.read`, `page.sites.read` |
| `…/edge/routes` | `page.routing.read`, `page.topology.read`, `page.sites.read` |
| `…/edge/policies` | `page.sessions.read`, `page.sites.read`, `page.platform.backup.read` |
| `…/edge/vpn-stats` | `page.vpn.read`, `page.sites.read` |
| Other `…/edge/*` (catch-all) | `page.platform.backup.read`, `page.sites.read`, `page.interfaces.read` |

Additional **in-route** gates exist (examples): `page.dhcp.write` + act `dhcp.clear_leases` on `POST …/edge/dhcp-leases/clear`; capability checks via `assertEdgeActAllowed` / adapter methods. See Sangfor/FortiGate refs for upstream mapping.

---

## Route catalog (108)

Tables below are generated from [`inventory/_nms-routes-raw.json`](inventory/_nms-routes-raw.json) plus `endpointPermission` rules. `R` = GET/HEAD; `W` = mutating methods when the route exports them.

### auth (13)

| Methods | Path | Tenant | Auth class | Legacy permission (GET / mutate) | Purpose |
| --- | --- | --- | --- | --- | --- |
| GET,POST | `/api/auth/activity` | control-plane | session (identity) | R: null (auth only)<br>W: null (auth only) | Auth activity |
| POST | `/api/auth/forgot-password` | control-plane | public / special | R: public / session<br>W: public / session | Forgot password |
| POST | `/api/auth/forgot-password/verify` | control-plane | public / special | R: public / session<br>W: public / session | Forgot password verify |
| GET | `/api/auth/google` | control-plane | public / special | R: public / session | Google OAuth start |
| GET | `/api/auth/google/callback` | control-plane | public / special | R: public / session | Google OAuth callback |
| POST | `/api/auth/login` | control-plane | public / special | R: public / session<br>W: public / session | Sign in |
| POST | `/api/auth/logout` | control-plane | session (identity) | R: public / session<br>W: public / session | Sign out |
| POST | `/api/auth/mfa/verify` | control-plane | session (identity) | R: null (auth only)<br>W: null (auth only) | Login MFA verify |
| POST | `/api/auth/register/complete` | control-plane | public / special | R: public / session<br>W: public / session | Register complete |
| POST | `/api/auth/register/start` | control-plane | public / special | R: public / session<br>W: public / session | Register start |
| POST | `/api/auth/register/verify` | control-plane | public / special | R: public / session<br>W: public / session | Register verify |
| GET,POST | `/api/auth/reset-password` | control-plane | public / special | R: public / session<br>W: public / session | Reset password |
| POST | `/api/auth/revoke-login` | control-plane | session (identity) | R: public / session<br>W: public / session | Revoke login |

### me (9)

| Methods | Path | Tenant | Auth class | Legacy permission (GET / mutate) | Purpose |
| --- | --- | --- | --- | --- | --- |
| GET,PATCH | `/api/me` | control-plane | session (identity) | R: null (auth only)<br>W: null (auth only) | Current profile |
| GET,POST | `/api/me/client` | control-plane | session (identity) | R: null (auth only)<br>W: null (auth only) | Active client bind |
| POST | `/api/me/mfa/confirm` | control-plane | session (identity) | R: null (auth only)<br>W: null (auth only) | MFA confirm |
| POST | `/api/me/mfa/disable` | control-plane | session (identity) | R: null (auth only)<br>W: null (auth only) | MFA disable self |
| POST | `/api/me/mfa/enroll` | control-plane | session (identity) | R: null (auth only)<br>W: null (auth only) | MFA enroll |
| POST | `/api/me/mfa/otp/send` | control-plane | session (identity) | R: null (auth only)<br>W: null (auth only) | MFA OTP send |
| POST | `/api/me/mfa/otp/verify` | control-plane | session (identity) | R: null (auth only)<br>W: null (auth only) | MFA OTP verify |
| POST | `/api/me/password` | control-plane | session (identity) | R: null (auth only)<br>W: null (auth only) | Change password |
| POST | `/api/me/welcome/complete` | control-plane | session (identity) | R: null (auth only)<br>W: null (auth only) | Complete welcome |

### clients (4)

| Methods | Path | Tenant | Auth class | Legacy permission (GET / mutate) | Purpose |
| --- | --- | --- | --- | --- | --- |
| GET,POST | `/api/clients` | control-plane | session + permission | R: clients.manage<br>W: clients.manage | Clients list / create |
| GET,PATCH,DELETE | `/api/clients/[id]` | control-plane | session + permission | R: clients.manage<br>W: clients.manage | Client detail |
| POST | `/api/clients/[id]/provision` | control-plane | session + permission | R: clients.manage<br>W: clients.manage | Provision client |
| GET | `/api/clients/check` | control-plane | session + permission | R: clients.manage | Client slug check |

### users (5)

| Methods | Path | Tenant | Auth class | Legacy permission (GET / mutate) | Purpose |
| --- | --- | --- | --- | --- | --- |
| GET,POST | `/api/users` | control-plane | session + permission | R: users.manage<br>W: users.manage | Users list / create |
| GET,PATCH,DELETE | `/api/users/[id]` | control-plane | session + permission | R: users.manage<br>W: users.manage | User detail |
| POST | `/api/users/[id]/mfa/disable` | control-plane | session + permission | R: users.manage<br>W: users.manage | Admin disable user MFA |
| GET,DELETE | `/api/users/[id]/sessions` | control-plane | session + permission | R: users.manage<br>W: users.manage | User sessions |
| POST | `/api/users/[id]/set-password-link` | control-plane | session + permission | R: users.manage<br>W: users.manage | Set-password link |

### invites (4)

| Methods | Path | Tenant | Auth class | Legacy permission (GET / mutate) | Purpose |
| --- | --- | --- | --- | --- | --- |
| GET,POST | `/api/invites` | control-plane | session + permission | R: users.manage<br>W: users.manage | Invites list / create |
| POST | `/api/invites/[id]/resend` | control-plane | session + permission | R: users.manage<br>W: users.manage | Resend invite |
| POST | `/api/invites/[id]/revoke` | control-plane | session + permission | R: users.manage<br>W: users.manage | Revoke invite |
| GET,POST | `/api/invites/accept` | control-plane | public / special | R: public<br>W: public | Accept invite |

### rbac (3)

| Methods | Path | Tenant | Auth class | Legacy permission (GET / mutate) | Purpose |
| --- | --- | --- | --- | --- | --- |
| GET,PATCH | `/api/permissions` | control-plane | session + permission | R: permissions.manage<br>W: permissions.manage | Permission policy |
| GET,POST | `/api/roles` | control-plane | session + permission | R: permissions.manage<br>W: permissions.manage | Roles list / create |
| PATCH,DELETE | `/api/roles/[id]` | control-plane | session + permission | R: permissions.manage<br>W: permissions.manage | Role update / delete |

### billing (5)

| Methods | Path | Tenant | Auth class | Legacy permission (GET / mutate) | Purpose |
| --- | --- | --- | --- | --- | --- |
| POST | `/api/billing/checkout` | control-plane | session (identity or scoped) | R: null (auth only)<br>W: null (auth only) | Billing checkout |
| POST | `/api/billing/checkout-stub` | control-plane | session (identity or scoped) | R: null (auth only)<br>W: null (auth only) | Checkout stub |
| POST | `/api/billing/checkout/confirm` | control-plane | session (identity or scoped) | R: null (auth only)<br>W: null (auth only) | Checkout confirm |
| GET | `/api/billing/subscription` | control-plane | session (identity or scoped) | R: null (auth only) | Subscription status |
| POST | `/api/billing/webhook` | control-plane | public / special | R: —<br>W: webhook secret | Stripe webhook |

### platform (8)

| Methods | Path | Tenant | Auth class | Legacy permission (GET / mutate) | Purpose |
| --- | --- | --- | --- | --- | --- |
| POST | `/api/error-reports` | control-plane | session (identity or scoped) | R: —<br>W: null (auth only) | Client error report ingest |
| GET,POST | `/api/notifications` | control-plane | session (identity or scoped) | R: null<br>W: null | In-app notifications |
| GET | `/api/platform/audit` | control-plane | session + permission | R: audit.read | Platform audit log |
| GET,POST | `/api/platform/backups` | control-plane | session + permission | R: platform.read<br>W: platform.write | Platform / device backups |
| GET,PATCH | `/api/platform/error-reports` | control-plane | session + permission | R: audit.read<br>W: audit.read | Admin error reports |
| GET | `/api/platform/health` | control-plane | session + permission | R: platform.read | Platform health |
| GET,PATCH | `/api/platform/intrusion` | control-plane | session + permission | R: intrusion.read<br>W: intrusion.read (+ SuperAdmin) | Intrusion events |
| GET,POST,DELETE | `/api/platform/settings` | control-plane | session + permission | R: platform.read<br>W: platform.write | Platform settings |

### sites (33)

| Methods | Path | Tenant | Auth class | Legacy permission (GET / mutate) | Purpose |
| --- | --- | --- | --- | --- | --- |
| GET,POST | `/api/location` | NMS-tenant | session + permission | R: security.read | sites.read<br>W: sites.manage | Location / Omada controller config |
| GET | `/api/providers` | NMS-tenant | session + permission | R: network.read | sites.read | platform.read | Provider registry list |
| GET | `/api/providers/[kind]` | NMS-tenant | session + permission | R: network.read | sites.read | platform.read | Provider kind detail |
| GET | `/api/site-options` | NMS-tenant | session (identity or scoped) | R: null (auth only) | Site picker options |
| GET,POST | `/api/sites` | NMS-tenant | session + permission | R: sites.read<br>W: sites.manage | Sites list / create |
| GET,PATCH,DELETE | `/api/sites/[id]` | NMS-tenant | session + permission | R: sites.read<br>W: sites.manage | Site detail / update / delete |
| GET | `/api/sites/[id]/adapter-status` | NMS-tenant | session + permission | R: sites.read | Adapter status |
| GET | `/api/sites/[id]/edge` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge status |
| GET,DELETE | `/api/sites/[id]/edge-endpoint-log` | NMS-tenant | session + permission | R: sites.read<br>W: sites.manage | Edge endpoint response log |
| GET | `/api/sites/[id]/edge/address-objects` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge address objects |
| GET | `/api/sites/[id]/edge/alarms` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge alarms |
| GET | `/api/sites/[id]/edge/arp` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge ARP |
| POST | `/api/sites/[id]/edge/backup` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read<br>W: network.write | platform.write | Edge config backup |
| GET | `/api/sites/[id]/edge/devices` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge devices |
| GET | `/api/sites/[id]/edge/dhcp-leases` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge DHCP leases |
| POST | `/api/sites/[id]/edge/dhcp-leases/clear` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read<br>W: network.write | platform.write | Bulk clear DHCP leases |
| GET | `/api/sites/[id]/edge/dhcp-servers` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge DHCP servers |
| GET | `/api/sites/[id]/edge/dns-map-prefixes` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge DNS map prefixes |
| GET | `/api/sites/[id]/edge/dns-mappings` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge DNS mappings |
| POST | `/api/sites/[id]/edge/flow-export` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read<br>W: network.write | platform.write | Edge flow export push |
| GET | `/api/sites/[id]/edge/health` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge home health |
| POST | `/api/sites/[id]/edge/interface` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read<br>W: network.write | platform.write | Edge interface mutate |
| GET | `/api/sites/[id]/edge/interface-traffic` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge interface traffic |
| GET | `/api/sites/[id]/edge/policies` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge policies |
| GET | `/api/sites/[id]/edge/routes` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge routes |
| GET | `/api/sites/[id]/edge/session-trend` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge session trend |
| GET | `/api/sites/[id]/edge/sessions` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge sessions |
| GET | `/api/sites/[id]/edge/traffic-apps` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge top app traffic |
| GET | `/api/sites/[id]/edge/traffic-ips` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge top IP traffic |
| GET | `/api/sites/[id]/edge/vpn-stats` | NMS-tenant | session + permission | R: network.read | platform.read | sites.read | Edge VPN stats |
| GET,POST,DELETE | `/api/sites/[id]/providers` | NMS-tenant | session + permission | R: sites.read<br>W: sites.manage | Site provider bindings |
| (see file) | `/api/sites/[id]/sangfor-endpoint-log` | NMS-tenant | session + permission | R: sites.read<br>W: sites.manage | Sangfor alias of edge-endpoint-log |
| POST | `/api/sites/test` | NMS-tenant | session + permission | R: sites.read<br>W: sites.manage | Site connection test |

### fortigate (1)

| Methods | Path | Tenant | Auth class | Legacy permission (GET / mutate) | Purpose |
| --- | --- | --- | --- | --- | --- |
| GET,POST,PUT,PATCH,DELETE | `/api/fortigate/[[...path]]` | NMS-tenant | session + permission | R: path-dependent (see FortiGate ref)<br>W: path-dependent | FortiGate catch-all proxy |

### omada (4)

| Methods | Path | Tenant | Auth class | Legacy permission (GET / mutate) | Purpose |
| --- | --- | --- | --- | --- | --- |
| GET | `/api/omada-clients` | NMS-tenant | session + permission | R: network.read | Omada live clients |
| GET | `/api/omada-health` | NMS-tenant | session + permission | R: monitoring.read | Omada health samples |
| GET | `/api/omada-lifecycle` | NMS-tenant | session + permission | R: network.read | Omada pending / firmware |
| GET | `/api/omada-traffic` | NMS-tenant | session + permission | R: monitoring.read | Omada traffic series |

### flows (3)

| Methods | Path | Tenant | Auth class | Legacy permission (GET / mutate) | Purpose |
| --- | --- | --- | --- | --- | --- |
| GET,POST | `/api/flows` | NMS-tenant | session + permission | R: flows.read<br>W: flows.manage | Flow records list / manage |
| GET,POST | `/api/flows/collector` | NMS-tenant | session + permission | R: flows.read<br>W: flows.manage | Flow collector control |
| POST | `/api/flows/ingest` | NMS-tenant | session + permission | R: flows.read<br>W: flows.manage | Flow ingest intake |

### incidents (3)

| Methods | Path | Tenant | Auth class | Legacy permission (GET / mutate) | Purpose |
| --- | --- | --- | --- | --- | --- |
| GET,POST | `/api/incidents` | NMS-tenant | session + permission | R: incidents.read<br>W: incidents.write | Incidents list / create |
| GET,POST,PATCH,DELETE | `/api/incidents/[id]` | NMS-tenant | session + permission | R: incidents.read<br>W: incidents.write | Incident detail |
| GET | `/api/incidents/assignees` | NMS-tenant | session + permission | R: incidents.write | Incident assignees |

### ops (13)

| Methods | Path | Tenant | Auth class | Legacy permission (GET / mutate) | Purpose |
| --- | --- | --- | --- | --- | --- |
| GET,POST | `/api/alerts` | NMS-tenant | session + permission | R: platform.read<br>W: platform.write | Alert rules / live alert API |
| GET | `/api/anomalies` | NMS-tenant | session + permission | R: monitoring.read | Anomaly listings |
| GET | `/api/availability` | NMS-tenant | session + permission | R: monitoring.read | Availability metrics |
| GET | `/api/capacity` | NMS-tenant | session + permission | R: monitoring.read | Capacity analytics |
| GET | `/api/device-access-history` | NMS-tenant | session + permission | R: security.read | network.read | Device access history |
| GET | `/api/endpoint-devices/resolve` | NMS-tenant | session + permission | R: security.read | network.read | Resolve endpoint device identity |
| GET | `/api/metrics` | NMS-tenant | session + permission | R: monitoring.read | Metrics query |
| GET,POST | `/api/nms` | NMS-tenant | session + permission | R: platform.read<br>W: platform.write | NMS control / snapshots |
| GET | `/api/overview` | NMS-tenant | session + permission | R: monitoring.read | Ops overview |
| GET,POST,PATCH,DELETE | `/api/reports` | NMS-tenant | session + permission | R: monitoring.read<br>W: network.write | Reports CRUD |
| GET | `/api/security-events` | NMS-tenant | session + permission | R: security.read | Security event feed |
| GET,POST | `/api/threat-response` | NMS-tenant | session + permission | R: security.read<br>W: security.write | security.remediate | Threat remediation center |
| GET,POST | `/api/topology` | NMS-tenant | session + permission | R: network.read<br>W: network.write | Topology discovery / layout |


<!-- generated rows: 108 -->


---

## Related surfaces (detail elsewhere)

| Surface | Document |
| --- | --- |
| `/api/fortigate/[[...path]]` | [fortigate-api-reference.md](fortigate-api-reference.md) |
| `/api/omada-*`, `/api/location` | [omada-api-reference.md](omada-api-reference.md) |
| `/api/sites/{id}/edge/*` | [sangfor-api-reference.md](sangfor-api-reference.md) + Phase 6 matrix |
| RBAC operator guide | [guides/RBAC.md](../guides/RBAC.md) |

## Regeneration

```bash
node scripts/nms-api-route-inventory.mjs
node scripts/nms-api-doc-catalog.mjs
```

## Counts

| Domain | Routes |
| ---: | ---: |
| auth | 13 |
| me | 9 |
| clients | 4 |
| users | 5 |
| invites | 4 |
| rbac (roles+permissions) | 3 |
| billing | 5 |
| platform (+ notifications + error-reports) | 8 |
| sites (+ providers + location + site-options + edge) | 33 |
| fortigate | 1 |
| omada | 4 |
| flows | 3 |
| incidents | 3 |
| ops (remaining analytics/security) | 13 |
| **Total** | **108** |


# NMS backend route inventory (Phase 0 lock)

**Locked:** 2026-11-27  
**Source:** All `app/api/**/route.ts` files (enumerated by script).  
**Count:** **108** route handlers.  
**Raw dump:** [`_nms-routes-raw.json`](_nms-routes-raw.json)  
**Classification helpers:** `lib/nms-api-paths.ts` (control-plane vs tenant), `lib/endpoint-permissions.ts`, `lib/permissions.ts`.

Methods are exported `GET` / `POST` / `PUT` / `PATCH` / `DELETE` from each `route.ts`. Nested `[id]` segments are literal App Router params.

## Counts by domain

| Domain | Route files |
| ---: | --- |
| sites (incl. edge + logs + providers) | 29 |
| auth | 13 |
| me | 9 |
| platform | 6 |
| users | 5 |
| billing | 5 |
| clients | 4 |
| invites | 4 |
| omada-* | 4 |
| flows | 3 |
| incidents | 3 |
| roles | 2 |
| providers | 2 |
| other single-route domains | 19 |
| **Total** | **108** |

---

## Auth (`/api/auth`)

| Methods | Path | File |
| --- | --- | --- |
| POST | `/api/auth/login` | `app/api/auth/login/route.ts` |
| POST | `/api/auth/logout` | `app/api/auth/logout/route.ts` |
| POST | `/api/auth/mfa/verify` | `app/api/auth/mfa/verify/route.ts` |
| POST | `/api/auth/register/start` | `app/api/auth/register/start/route.ts` |
| POST | `/api/auth/register/verify` | `app/api/auth/register/verify/route.ts` |
| POST | `/api/auth/register/complete` | `app/api/auth/register/complete/route.ts` |
| GET | `/api/auth/google` | `app/api/auth/google/route.ts` |
| GET | `/api/auth/google/callback` | `app/api/auth/google/callback/route.ts` |
| POST | `/api/auth/forgot-password` | `app/api/auth/forgot-password/route.ts` |
| POST | `/api/auth/forgot-password/verify` | `app/api/auth/forgot-password/verify/route.ts` |
| GET, POST | `/api/auth/reset-password` | `app/api/auth/reset-password/route.ts` |
| POST | `/api/auth/revoke-login` | `app/api/auth/revoke-login/route.ts` |
| GET, POST | `/api/auth/activity` | `app/api/auth/activity/route.ts` |

## Me (`/api/me`) — control-plane

| Methods | Path | File |
| --- | --- | --- |
| GET, PATCH | `/api/me` | `app/api/me/route.ts` |
| GET, POST | `/api/me/client` | `app/api/me/client/route.ts` |
| POST | `/api/me/password` | `app/api/me/password/route.ts` |
| POST | `/api/me/welcome/complete` | `app/api/me/welcome/complete/route.ts` |
| POST | `/api/me/mfa/enroll` | `app/api/me/mfa/enroll/route.ts` |
| POST | `/api/me/mfa/confirm` | `app/api/me/mfa/confirm/route.ts` |
| POST | `/api/me/mfa/disable` | `app/api/me/mfa/disable/route.ts` |
| POST | `/api/me/mfa/otp/send` | `app/api/me/mfa/otp/send/route.ts` |
| POST | `/api/me/mfa/otp/verify` | `app/api/me/mfa/otp/verify/route.ts` |

## Clients / users / invites / roles / permissions — control-plane

| Methods | Path | File |
| --- | --- | --- |
| GET, POST | `/api/clients` | `app/api/clients/route.ts` |
| GET | `/api/clients/check` | `app/api/clients/check/route.ts` |
| GET, PATCH, DELETE | `/api/clients/[id]` | `app/api/clients/[id]/route.ts` |
| POST | `/api/clients/[id]/provision` | `app/api/clients/[id]/provision/route.ts` |
| GET, POST | `/api/users` | `app/api/users/route.ts` |
| GET, PATCH, DELETE | `/api/users/[id]` | `app/api/users/[id]/route.ts` |
| POST | `/api/users/[id]/mfa/disable` | `app/api/users/[id]/mfa/disable/route.ts` |
| GET, DELETE | `/api/users/[id]/sessions` | `app/api/users/[id]/sessions/route.ts` |
| POST | `/api/users/[id]/set-password-link` | `app/api/users/[id]/set-password-link/route.ts` |
| GET, POST | `/api/invites` | `app/api/invites/route.ts` |
| GET, POST | `/api/invites/accept` | `app/api/invites/accept/route.ts` |
| POST | `/api/invites/[id]/resend` | `app/api/invites/[id]/resend/route.ts` |
| POST | `/api/invites/[id]/revoke` | `app/api/invites/[id]/revoke/route.ts` |
| GET, POST | `/api/roles` | `app/api/roles/route.ts` |
| PATCH, DELETE | `/api/roles/[id]` | `app/api/roles/[id]/route.ts` |
| GET, PATCH | `/api/permissions` | `app/api/permissions/route.ts` |

## Billing — control-plane

| Methods | Path | File |
| --- | --- | --- |
| POST | `/api/billing/checkout` | `app/api/billing/checkout/route.ts` |
| POST | `/api/billing/checkout/confirm` | `app/api/billing/checkout/confirm/route.ts` |
| POST | `/api/billing/checkout-stub` | `app/api/billing/checkout-stub/route.ts` |
| GET | `/api/billing/subscription` | `app/api/billing/subscription/route.ts` |
| POST | `/api/billing/webhook` | `app/api/billing/webhook/route.ts` |

## Platform — mostly control-plane prefixes

| Methods | Path | File |
| --- | --- | --- |
| GET | `/api/platform/audit` | `app/api/platform/audit/route.ts` |
| GET, POST | `/api/platform/backups` | `app/api/platform/backups/route.ts` |
| GET, PATCH | `/api/platform/error-reports` | `app/api/platform/error-reports/route.ts` |
| GET | `/api/platform/health` | `app/api/platform/health/route.ts` |
| GET, PATCH | `/api/platform/intrusion` | `app/api/platform/intrusion/route.ts` |
| GET, POST, DELETE | `/api/platform/settings` | `app/api/platform/settings/route.ts` |
| POST | `/api/error-reports` | `app/api/error-reports/route.ts` |
| GET, POST | `/api/notifications` | `app/api/notifications/route.ts` |

## Sites & providers

| Methods | Path | File |
| --- | --- | --- |
| GET, POST | `/api/sites` | `app/api/sites/route.ts` |
| POST | `/api/sites/test` | `app/api/sites/test/route.ts` |
| GET, PATCH, DELETE | `/api/sites/[id]` | `app/api/sites/[id]/route.ts` |
| GET | `/api/sites/[id]/adapter-status` | `app/api/sites/[id]/adapter-status/route.ts` |
| GET, POST, DELETE | `/api/sites/[id]/providers` | `app/api/sites/[id]/providers/route.ts` |
| GET | `/api/providers` | `app/api/providers/route.ts` |
| GET | `/api/providers/[kind]` | `app/api/providers/[kind]/route.ts` |
| GET, POST | `/api/location` | `app/api/location/route.ts` |
| GET | `/api/site-options` | `app/api/site-options/route.ts` |

## Edge API (`/api/sites/[id]/edge/*`)

| Methods | Path | File |
| --- | --- | --- |
| GET | `/api/sites/[id]/edge` | `app/api/sites/[id]/edge/route.ts` |
| GET | `/api/sites/[id]/edge/health` | `app/api/sites/[id]/edge/health/route.ts` |
| GET | `/api/sites/[id]/edge/devices` | `app/api/sites/[id]/edge/devices/route.ts` |
| GET | `/api/sites/[id]/edge/arp` | `app/api/sites/[id]/edge/arp/route.ts` |
| GET | `/api/sites/[id]/edge/routes` | `app/api/sites/[id]/edge/routes/route.ts` |
| GET | `/api/sites/[id]/edge/sessions` | `app/api/sites/[id]/edge/sessions/route.ts` |
| GET | `/api/sites/[id]/edge/policies` | `app/api/sites/[id]/edge/policies/route.ts` |
| GET | `/api/sites/[id]/edge/vpn-stats` | `app/api/sites/[id]/edge/vpn-stats/route.ts` |
| GET | `/api/sites/[id]/edge/alarms` | `app/api/sites/[id]/edge/alarms/route.ts` |
| GET | `/api/sites/[id]/edge/traffic-ips` | `app/api/sites/[id]/edge/traffic-ips/route.ts` |
| GET | `/api/sites/[id]/edge/traffic-apps` | `app/api/sites/[id]/edge/traffic-apps/route.ts` |
| GET | `/api/sites/[id]/edge/session-trend` | `app/api/sites/[id]/edge/session-trend/route.ts` |
| GET | `/api/sites/[id]/edge/interface-traffic` | `app/api/sites/[id]/edge/interface-traffic/route.ts` |
| GET | `/api/sites/[id]/edge/dhcp-leases` | `app/api/sites/[id]/edge/dhcp-leases/route.ts` |
| POST | `/api/sites/[id]/edge/dhcp-leases/clear` | `app/api/sites/[id]/edge/dhcp-leases/clear/route.ts` |
| GET | `/api/sites/[id]/edge/dhcp-servers` | `app/api/sites/[id]/edge/dhcp-servers/route.ts` |
| GET | `/api/sites/[id]/edge/dns-mappings` | `app/api/sites/[id]/edge/dns-mappings/route.ts` |
| GET | `/api/sites/[id]/edge/dns-map-prefixes` | `app/api/sites/[id]/edge/dns-map-prefixes/route.ts` |
| GET | `/api/sites/[id]/edge/address-objects` | `app/api/sites/[id]/edge/address-objects/route.ts` |
| POST | `/api/sites/[id]/edge/interface` | `app/api/sites/[id]/edge/interface/route.ts` |
| POST | `/api/sites/[id]/edge/backup` | `app/api/sites/[id]/edge/backup/route.ts` |
| POST | `/api/sites/[id]/edge/flow-export` | `app/api/sites/[id]/edge/flow-export/route.ts` |
| GET, DELETE | `/api/sites/[id]/edge-endpoint-log` | `app/api/sites/[id]/edge-endpoint-log/route.ts` |
| GET, DELETE | `/api/sites/[id]/sangfor-endpoint-log` | `app/api/sites/[id]/sangfor-endpoint-log/route.ts` (re-exports edge-endpoint-log) |

## FortiGate proxy

| Methods | Path | File |
| --- | --- | --- |
| GET, POST, PUT, PATCH, DELETE | `/api/fortigate/[[...path]]` | `app/api/fortigate/[[...path]]/route.ts` |

Catch-all: forwards to FortiOS `/api/v2/{path}` for authorized sites. Path catalog for device segments: [`fortigate-paths.md`](fortigate-paths.md).

## Omada wrappers

| Methods | Path | File |
| --- | --- | --- |
| GET | `/api/omada-clients` | `app/api/omada-clients/route.ts` |
| GET | `/api/omada-health` | `app/api/omada-health/route.ts` |
| GET | `/api/omada-traffic` | `app/api/omada-traffic/route.ts` |
| GET | `/api/omada-lifecycle` | `app/api/omada-lifecycle/route.ts` |

## Flows

| Methods | Path | File |
| --- | --- | --- |
| GET, POST | `/api/flows` | `app/api/flows/route.ts` |
| POST | `/api/flows/ingest` | `app/api/flows/ingest/route.ts` |
| GET, POST | `/api/flows/collector` | `app/api/flows/collector/route.ts` |

## Ops / analytics / security

| Methods | Path | File |
| --- | --- | --- |
| GET | `/api/overview` | `app/api/overview/route.ts` |
| GET | `/api/metrics` | `app/api/metrics/route.ts` |
| GET, POST | `/api/topology` | `app/api/topology/route.ts` |
| GET, POST | `/api/alerts` | `app/api/alerts/route.ts` |
| GET | `/api/anomalies` | `app/api/anomalies/route.ts` |
| GET | `/api/availability` | `app/api/availability/route.ts` |
| GET | `/api/capacity` | `app/api/capacity/route.ts` |
| GET, POST, PATCH, DELETE | `/api/reports` | `app/api/reports/route.ts` |
| GET | `/api/security-events` | `app/api/security-events/route.ts` |
| GET, POST | `/api/threat-response` | `app/api/threat-response/route.ts` |
| GET, POST | `/api/incidents` | `app/api/incidents/route.ts` |
| GET | `/api/incidents/assignees` | `app/api/incidents/assignees/route.ts` |
| GET, POST, PATCH, DELETE | `/api/incidents/[id]` | `app/api/incidents/[id]/route.ts` |
| GET | `/api/device-access-history` | `app/api/device-access-history/route.ts` |
| GET | `/api/endpoint-devices/resolve` | `app/api/endpoint-devices/resolve/route.ts` |
| GET, POST | `/api/nms` | `app/api/nms/route.ts` |

## Auth / tenant notes (inventory only)

- Control-plane prefixes: `lib/nms-api-paths.ts` (`/api/me`, `/api/auth`, `/api/clients`, `/api/users`, `/api/invites`, `/api/billing`, `/api/roles`, `/api/permissions`, `/api/notifications`, `/api/platform/*`, `/api/error-reports`).
- Unknown `/api/*` paths fail closed as **tenant** (require bound NMS client).
- Permission maps and per-route RBAC detail are deferred to Phase 5.

## Reference

Canonical catalog: [`../nms-backend-api-reference.md`](../nms-backend-api-reference.md) (Phase 5).

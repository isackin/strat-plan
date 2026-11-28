# API documentation conventions

Rules for every document under `documentation/api/`. Follow these so FortiGate, Omada, Sangfor, NMS backend, and edge matrix docs stay consistent and evidence-backed.

## Audience

- **Primary:** developers and integrators working on this NMS codebase.
- **Not:** operator UI copy. Do not put environment variable names, adapter registry internals, or deploy enablement steps into operator-facing product screens. Those belong in guides/runbooks, not in the admin UI.

## Evidence rules

1. **Code-sourced only.** Every path in a reference must appear in an inventory lock under [`inventory/`](inventory/) or be added to that inventory in the same change with a cited source file.
2. **No invented vendor APIs.** Do not document FortiOS / Omada / Athena endpoints the NMS does not call, unless clearly labeled as watch-catalog-only or probe-only.
3. **Prefer inventory over memory.** If Phase 0 inventories and a draft disagree, the inventory wins until a fresh code sweep updates it.
4. **Secrets never appear.** No live tokens, passwords, cookies, PEM material, client secrets, or real hostnames in examples. Use placeholders: `<fortigate-host>`, `<omadacId>`, `<site-id>`, `<token>`.

## Endpoint entry template

Use this shape for each documented endpoint (adapt columns for tables when denser catalogs are clearer):

```markdown
### METHOD /path

| Field | Value |
| --- | --- |
| Auth | NMS session / public / device credential (see legend) |
| Permission | `page.*.read` or legacy map entry, if any |
| Tenant | control-plane / NMS-tenant (`lib/nms-api-paths.ts`) |
| Purpose | Operator/integrator outcome in one sentence |
| Query / body | Only fields validated in code |
| Response | High-level shape; omit secret fields |
| Upstream | Vendor path if this NMS route proxies or adapts |
| Source | `path/to/file.ts` |
| Mutability | read / write / capability-gated |
```

## Auth legends

### NMS HTTP API (browser → Next.js)

| Legend | Meaning |
| --- | --- |
| **Public** | No session required (e.g. login start, some invite accept, billing webhook patterns). Still validate inputs. |
| **Session** | Cookie session via `requireAuth` / `withTenantActor` (`lib/auth.ts`). |
| **CSRF** | Non-GET/HEAD/OPTIONS must pass same-origin checks (`assertSameOrigin`). |
| **Control-plane** | Path allowlisted in `lib/nms-api-paths.ts` for unbound SuperAdmin control-plane use. |
| **NMS-tenant** | Any other `/api/*` path; requires a bound NMS client session (fail closed). |
| **Site-scoped** | Handler also checks actor site access (`lib/site-access`). |

Device credentials (Forti token, Omada client secret, Sangfor password) are **never** returned to the browser. The NMS injects them server-side.

### FortiGate (NMS → device)

| Legend | Meaning |
| --- | --- |
| **Bearer** | `Authorization: Bearer <api-token>` |
| **VDOM** | Device query `vdom` from site config |
| **Proxy** | Browser calls `/api/fortigate/{path}`; server calls `{host}/api/v2/{path}` |

### Omada (NMS → controller)

| Legend | Meaning |
| --- | --- |
| **Client credentials** | `POST /openapi/authorize/token?grant_type=client_credentials` |
| **AccessToken** | Header `Authorization: AccessToken=<token>` |
| **Site prefix** | `/openapi/v1/{omadacId}/sites/{omadaSiteId}` |

### Sangfor Athena (NMS → NGFW)

| Legend | Meaning |
| --- | --- |
| **Session cookie** | Login then `Cookie: token=<loginResult.token>` |
| **Namespace** | Default `public` |
| **v1 / batch** | `/api/v1/namespaces/{ns}/…` vs `/api/batch/v1/namespaces/{ns}/…` |
| **Invoked** | Call site exists in `lib/providers/sangfor/` |
| **Watch-only** | Listed in `SANGFOR_WATCH_ENDPOINTS` but not confirmed as a call site |

## Mutability and capability gates

| Label | Meaning |
| --- | --- |
| **read** | GET (or equivalent) that does not change device/config state |
| **write** | Creates, updates, deletes, or triggers device acts |
| **capability-gated** | Requires a provider capability (edge matrix / adapter); may return empty or 403 when unsupported |
| **probe-only** | Used by capability probes, not a production product helper |
| **watch-only** | Catalogued for scope; not productized until invoked |

## Pagination and bounds

When documenting list endpoints, record the **server** bounds from code (do not invent):

- Edge resources: `clampEdgeResourcePageSize` in `lib/edge-resources.ts`
- Sangfor lists: `_start` / `_length`, max length 200 (`SANGFOR_WATCH_ENDPOINTS.listLengthMax`)
- Omada pages: `page` / `pageSize` as constructed in `lib/location-providers/omada.ts`
- FortiGate: `start` / `count` (and related) when passed through the proxy

Always note whether ordering is deterministic and what the unique tie-breaker is, when the handler defines one.

## Errors and responses

- Document status codes the handler actually returns (401/403 auth, 400 validation, 404 missing site/resource, 502/upstream failures when coded).
- Prefer the handler’s JSON error fields as implemented; do not invent a global error schema if the route does not share one.
- Never document raw upstream credentials or full secret-bearing payloads.

## Cross-linking

| Surface | Inventory | Reference (phases) |
| --- | --- | --- |
| FortiGate | [`inventory/fortigate-paths.md`](inventory/fortigate-paths.md) | [`fortigate-api-reference.md`](fortigate-api-reference.md) |
| Omada | [`inventory/omada-paths.md`](inventory/omada-paths.md) | [`omada-api-reference.md`](omada-api-reference.md) |
| Sangfor | [`inventory/sangfor-paths.md`](inventory/sangfor-paths.md) | [`sangfor-api-reference.md`](sangfor-api-reference.md) |
| NMS backend | [`inventory/nms-routes.md`](inventory/nms-routes.md) | [`nms-backend-api-reference.md`](nms-backend-api-reference.md) |
| Edge matrix | edge routes in NMS inventory + vendor inventories | [`edge-api-matrix.md`](edge-api-matrix.md) |

Link inventories from each reference’s header. Prefer `/api/sites/{id}/edge/…` over `/api/fortigate/…` for new vendor-agnostic UI guidance when both exist.

## Stale path policy

- Mark legacy aliases explicitly (e.g. FortiOS 7.2-era `log/…/security/…`, `monitor/ips/stats`).
- Do not present remapped or removed device paths as current primary paths.
- When refreshing a reference, bump **Last updated** and note what changed in one line under the header.

## File naming

- Inventories: `documentation/api/inventory/{surface}-paths.md` or `nms-routes.md`
- References: `documentation/api/{surface}-api-reference.md`
- Hub: `documentation/api/README.md`
- This file: `documentation/api/conventions.md`

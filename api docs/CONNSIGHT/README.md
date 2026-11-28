# API documentation

Single entry point for NMS and vendor API documentation. Paths are locked from code; see [conventions](conventions.md) before editing.

## How to read this set

1. Start with [conventions](conventions.md) (auth legends, evidence rules, entry template).
2. Use **inventories** for exhaustive path lists and source citations.
3. Use **references** for auth, request/response, and proxy/adapter mapping prose.
4. Prefer vendor-neutral [`/api/sites/{id}/edge/…`](inventory/nms-routes.md) for multi-vendor UI work; treat `/api/fortigate/…` as transitional for Forti-specific reads.
5. See [gap-report.md](gap-report.md) for verification results and intentional product gaps.

## Inventories (Phase 0 — locked)

| Document | Surface |
| --- | --- |
| [inventory/README.md](inventory/README.md) | Inventory index + regenerators |
| [inventory/fortigate-paths.md](inventory/fortigate-paths.md) | FortiOS `/api/v2/…` used by NMS |
| [inventory/omada-paths.md](inventory/omada-paths.md) | Omada OpenAPI + `omada-*` wrappers |
| [inventory/sangfor-paths.md](inventory/sangfor-paths.md) | Athena invoked vs watch-catalog |
| [inventory/nms-routes.md](inventory/nms-routes.md) | All 108 NMS `app/api/**` handlers |

## References

| Document | Phase | Status |
| --- | --- | --- |
| [fortigate-api-reference.md](fortigate-api-reference.md) | 2 | Done |
| [omada-api-reference.md](omada-api-reference.md) | 3 | Done |
| [sangfor-api-reference.md](sangfor-api-reference.md) | 4 | Done |
| [nms-backend-api-reference.md](nms-backend-api-reference.md) | 5 | Done |
| [edge-api-matrix.md](edge-api-matrix.md) | 6 | Done |
| [gap-report.md](gap-report.md) | 7 | Done |

## Architecture (request flow)

```mermaid
flowchart LR
  UI[Admin_UI] --> NMS[NMS_app_api]
  NMS --> Edge["/api/sites/id/edge"]
  NMS --> FortiProxy["/api/fortigate"]
  NMS --> OmadaApi["/api/omada-*"]
  Edge --> FG[FortiGate_v2]
  Edge --> SF[Sangfor_Athena]
  OmadaApi --> OM[Omada_OpenAPI]
  FortiProxy --> FG
```

## Related docs outside this folder

| Topic | Location |
| --- | --- |
| Sites / credentials setup | [guides/SITES-SETUP.md](../guides/SITES-SETUP.md) |
| RBAC | [guides/RBAC.md](../guides/RBAC.md) |
| Legacy FortiGate TOR + API notes | [fortigate/fortigate-nms-api-reference.md](../fortigate/fortigate-nms-api-reference.md) (canonical paths: [fortigate-api-reference.md](fortigate-api-reference.md)) |
| Omada topology contract | [topology/omada-openapi-topology.md](../topology/omada-openapi-topology.md) |
| Multi-vendor plans / Sangfor runbooks | [multi-vendor/](../multi-vendor/) |
| Athena PDF guide | [sangfor docs/](../sangfor%20docs/) |

## Regeneration / verification

```bash
node scripts/nms-api-route-inventory.mjs
node scripts/nms-api-doc-catalog.mjs
node scripts/nms-api-docs-verify.mjs
```

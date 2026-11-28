# API documentation gap report (Phase 7)

**Verified:** 2026-11-27  
**Evidence dump:** [inventory/_phase7-verify.json](inventory/_phase7-verify.json)

This report records what the Phase 7 cross-check proved, known product gaps that are intentional (not doc defects), and remaining documentation limitations.

---

## 1. Cross-check results (passed)

| Check | Result |
| --- | --- |
| Live `app/api/**/route.ts` vs inventory lock | **108 = 108**, no only-live / only-lock diffs |
| `lib/api.ts` unique paths vs FortiGate inventory | **88 / 88** present |
| `lib/api.ts` unique paths vs FortiGate reference (+ Appendix A) | **88 / 88** present |
| All 16 edge resource ids in edge matrix | **0 missing** |
| NMS backend reference covers every live route path | **0 missing** |
| Secret-like literals in `documentation/api/` | **0 hits** |
| Omada probe-only paths documented | Present in inventory + reference |

Regenerate checks:

```bash
node scripts/nms-api-route-inventory.mjs
node scripts/nms-api-docs-verify.mjs
```

---

## 2. Intentional product / scope gaps (not missing docs)

These are real system boundaries; docs already call them out.

| Gap | Surface | Notes |
| --- | --- | --- |
| FortiGate edge catalog depth | Edge API | Only `devices`, `sessions`, `arp` in `supportedEdgeResources`; other Forti reads stay on `/api/fortigate` or topology/metrics routes |
| Sangfor watch-catalog paths | Athena | Listed in `SANGFOR_WATCH_ENDPOINTS` but not invoked — see [sangfor-api-reference.md](sangfor-api-reference.md) §4 |
| Omada probe-only OpenAPI | Omada | `poe-info`, `gateways/{mac}/wan-status`, `devices/incidents` — probe matrix only |
| Sangfor flow export config push | Acts | Explicit non-goal (no Athena REST export-config) |
| Sangfor config backup via edge | Acts | FTP-hop non-goal until password+FTP pilot; matrix **U** |
| FortiGate `mutateInterface` / `pushFlowExportConfig` on adapter | Acts | Capabilities declared; adapter methods absent — edge status will not advertise those acts; transitional Forti proxy may still apply |
| Omada not on `/edge/*` | Architecture | Location controller; wrappers are `/api/omada-*` + `/api/location` |
| Legacy FortiOS security log paths | FortiGate | Proxy remaps only; not primary catalog paths |
| Support matrix **P** levels | Multi-vendor | Sangfor many surfaces remain partial until signed live_lab evidence |

---

## 3. Documentation limitations

| Limitation | Mitigation |
| --- | --- |
| NMS route catalog lists purpose + auth/RBAC, not full request/response schemas per route | Read the matching `app/api/**/route.ts`; expand schemas only when a consumer needs them |
| Page.* preferred permissions for some edge resources are summarized, not every OR-combination exhaustively tested in this doc set | `lib/edge-resource-access.ts`, `lib/permissions.ts` |
| Legacy TOR FortiGate narrative under `documentation/fortigate/` may still show stale path strings | Banner points to canonical `documentation/api/fortigate-api-reference.md` |
| Env-driven proxy mode names appear in FortiGate reference (integrator-facing) | Keep out of operator UI copy; runbooks/guides own deploy enablement |

---

## 4. Deliverable checklist

| Deliverable | Status |
| --- | --- |
| [inventory/](inventory/) path locks | Done |
| [conventions.md](conventions.md) | Done |
| [fortigate-api-reference.md](fortigate-api-reference.md) | Done (+ Appendix A index) |
| [omada-api-reference.md](omada-api-reference.md) | Done |
| [sangfor-api-reference.md](sangfor-api-reference.md) | Done |
| [nms-backend-api-reference.md](nms-backend-api-reference.md) | Done |
| [edge-api-matrix.md](edge-api-matrix.md) | Done |
| [README.md](README.md) hub | Done |
| This gap report | Done |

---

## 5. Maintenance

When adding an `app/api/**/route.ts`, vendor path, or edge resource:

1. Update the matching inventory file and regenerate `_nms-routes-raw.json` if routes changed.
2. Update the matching reference / edge matrix in the same change.
3. Run `node scripts/nms-api-docs-verify.mjs` and refresh `_phase7-verify.json` / this report if counts change.

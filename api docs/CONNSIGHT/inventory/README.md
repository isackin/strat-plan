# API inventory locks (Phase 0)

Code-sourced path locks for the API documentation sweep. Do not invent endpoints beyond these files without a new code sweep.

| File | Surface | Locked |
| --- | --- | --- |
| [fortigate-paths.md](fortigate-paths.md) | FortiOS `/api/v2/…` used by NMS + proxy notes | 2026-11-27 |
| [omada-paths.md](omada-paths.md) | Omada OpenAPI + `omada-*` wrappers | 2026-11-27 |
| [sangfor-paths.md](sangfor-paths.md) | Athena invoked vs watch-catalog | 2026-11-27 |
| [nms-routes.md](nms-routes.md) | All 108 NMS `app/api/**/route.ts` handlers | 2026-11-27 |
| [_nms-routes-raw.json](_nms-routes-raw.json) | Machine dump of path + methods | 2026-11-27 |
| [_phase7-verify.json](_phase7-verify.json) | Phase 7 cross-check evidence | 2026-11-27 |

## Regeneration

```bash
node scripts/nms-api-route-inventory.mjs
node scripts/nms-api-docs-verify.mjs
```

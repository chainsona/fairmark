---
date: 2026-12-07
type: workflow
status: validated
related_specs:
  - ../specs/01a246a3947973bd-fairmark-rwa-reconciliation.md
evidence_links:
  - ../../infra/mkr/README.md
  - ../../infra/mkr/cloudflared/config.yml
  - ../../apps/mobile/constants/app-config.ts
  - ../../apps/mobile/plugins/with-fairmark-android.js
  - ../../apps/api/src/lib/public-pages.ts
  - ./01a2528e131a71b8-dapp-store-permissions-rejection.md
---

# fairmark.trade Domain Cutover

## Context

FairMark moved its public identity from `fairmark.chainsona.dev` to `fairmark.trade` (registered at Namecheap on 2026-12-07) before the `v1.0.1` Solana dApp Store resubmission. The code rename (app API default, home-screen widget, Share Proof link, API legal pages, store listing, launch kit) sat uncommitted while the domain still served the Namecheap parking page, so shipping it would have pointed the APK at a dead host.

## What Was Done

1. **Zone:** `fairmark.trade` was already an active Cloudflare zone (nameservers `aspen`/`ricardo`). Parking records were replaced: apex is now a proxied `CNAME` to the `fairmark-maikers` tunnel, `www` is a proxied `CNAME` to the apex with a `301` dynamic redirect, and Always Use HTTPS is on.
2. **Routing constraint:** the tunnel is locally managed (`config_src=local`) and its ingress only matches `fairmark.chainsona.dev` and `fairmark.maikers.com`. Origin Rule Host header override returned `not entitled to use the HostHeader override` on this plan.
3. **Temporary bridge:** while SSH to the origin was unavailable, the Worker `fairmark-trade-proxy` on route `fairmark.trade/*` forwarded to `https://fairmark.chainsona.dev` (`a9029ec`).
4. **Origin fix on `mkr`:** the tunnel runs on `mkr` (`142.132.235.25`, the Coolify control-plane host; the `talos1` SSH alias pointed to it on a stale port). `fairmark.trade` was added to `/opt/fairmark/cloudflared/config.yml`, validated with `cloudflared tunnel ingress validate`, and `fairmark-tunnel` restarted (connections re-registered within a second). The Worker route and script were then deleted, and the config is mirrored in [`infra/mkr`](../../infra/mkr/README.md).
5. **Code cutover:** the rename was reviewed (launch-kit edits were checked to be domain-only), tested, and committed only after the domain served live data (`d45f89c`). The API on `mkr` was then rebuilt from it (rollback image `fairmark-fairmark-api:rollback-20261207`), so `/privacy` and `/terms` link to `fairmark.trade`.
6. **APK:** `fairmark-v1.0.1-seeker.apk` was rebuilt from a clean checkout of `d45f89c` so the bundle and widget default to `https://fairmark.trade`.

## Evidence

- Via public resolvers `1.1.1.1` and `8.8.8.8`, `fairmark.trade` resolves to Cloudflare (`188.114.96.2`, `188.114.97.2`).
- After the Worker removal, `/health`, `/api/widget/summary`, `/privacy`, `/terms`, and `/` return `200` straight through the tunnel; `fairmark.chainsona.dev` and `fairmark.maikers.com` still return `200`.
- The live `/privacy` page references only `fairmark.trade`.
- `https://www.fairmark.trade/privacy?x=1` → `301 https://fairmark.trade/privacy?x=1`; `http://fairmark.trade/health` → `301` to HTTPS.
- Mobile `60/60` and API `27/27` tests pass on the renamed tree.

## Reusable Pattern

- Make the new domain serve production data **before** committing code that defaults to it, and build store APKs from a clean checkout of that commit.
- With a locally managed tunnel, a new hostname needs an ingress rule on the host; Origin Rule Host header override is not on this Cloudflare plan. A Worker can bridge the gap, but keep the apex record pointed at the tunnel so removing it later needs no DNS change.
- Look up which server a tunnel runs on from its connector IP (`cfd_tunnel/<id>/connections`) and match it to the Maikers ops inventory, not to `~/.ssh/config` aliases.
- Keep the old hostname live: shipped `v1.0.0` installs and saved widget `api_url` preferences still call `fairmark.chainsona.dev`.

## Limits

- FairMark runs on `mkr` next to Coolify and the shared PostgreSQL, not on `mkr-workers`; the owner chose to keep it there (2026-12-07). Its containers are capped at `256m` + `128m`.
- A Mac that resolved `fairmark.trade` during the parking period keeps the old answer until its DNS cache expires or is flushed.

## Follow-ups

| Action | Owner | Status |
| --- | --- | --- |
| Add `fairmark.trade` to the tunnel ingress on `mkr`, delete the Worker | Soona | done (2026-12-07) |
| Redeploy `apps/api` from `d45f89c` on `mkr` | Soona | done (2026-12-07) |
| Resubmit `v1.0.1` in the dApp Store portal | Soona | open |

## Follow-up Check

`curl -s -o /dev/null -w "%{http_code}" https://fairmark.trade/health` returns `200`, and `docker logs fairmark-tunnel` on `mkr` shows no repeated `ERR` lines after the last restart.

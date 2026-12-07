---
date: 2026-12-07
type: workflow
status: validated
related_specs:
  - ../specs/01a246a3947973bd-fairmark-rwa-reconciliation.md
evidence_links:
  - ../../infra/cloudflare/fairmark-trade-proxy/README.md
  - ../../infra/cloudflare/fairmark-trade-proxy/worker.mjs
  - ../../infra/cloudflare/fairmark-trade-proxy/worker.test.mjs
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
3. **Bridge:** the Worker [`fairmark-trade-proxy`](../../infra/cloudflare/fairmark-trade-proxy/README.md) on route `fairmark.trade/*` forwards to `https://fairmark.chainsona.dev`, keeps method, headers, query, and body, and rewrites `Location` headers back to `fairmark.trade` (`a9029ec`).
4. **Code cutover:** the rename was reviewed (launch-kit edits were checked to be domain-only), tested, and committed only after the domain served live data (`d45f89c`).
5. **APK:** `fairmark-v1.0.1-seeker.apk` was rebuilt from a clean checkout of `d45f89c` so the bundle and widget default to `https://fairmark.trade`.

## Evidence

- Via public resolvers `1.1.1.1` and `8.8.8.8`, `fairmark.trade` resolves to Cloudflare (`188.114.96.2`, `188.114.97.2`).
- `/health`, `/api/widget/summary`, `/privacy`, `/terms`, and `/` return `200` through the edge; `/health` reports `service=fairmark-api`.
- `https://www.fairmark.trade/privacy?x=1` → `301 https://fairmark.trade/privacy?x=1`; `http://fairmark.trade/health` → `301` to HTTPS.
- Worker unit tests: `node --test infra/cloudflare/fairmark-trade-proxy/` passes 5/5.
- Mobile `60/60` and API `27/27` tests pass on the renamed tree.

## Reusable Pattern

- Make the new domain serve production data **before** committing code that defaults to it, and build store APKs from a clean checkout of that commit.
- When a tunnel is locally managed and the plan lacks Host header override, a small Worker on the new hostname is the fastest Cloudflare-only bridge. Keep the apex record pointed at the tunnel so removing the Worker later needs no DNS change.
- Keep the old hostname live: shipped `v1.0.0` installs and saved widget `api_url` preferences still call `fairmark.chainsona.dev`.

## Limits

- Every API request on `fairmark.trade` pays one extra Worker hop and counts against the account's Workers request quota.
- The running API container still serves the pre-rename legal pages (links show `fairmark.chainsona.dev`) until `apps/api` is redeployed on the origin host.
- A Mac that resolved `fairmark.trade` during the parking period keeps the old answer until its DNS cache expires or is flushed.

## Follow-ups

| Action | Owner | Status |
| --- | --- | --- |
| Add `hostname: fairmark.trade` to the `fairmark-maikers` tunnel `config.yml` on the origin host, then delete the Worker route | Soona | open |
| Redeploy `apps/api` from `d45f89c` so `/privacy` and `/terms` link to `fairmark.trade` | Soona | open |
| Resubmit `v1.0.1` in the dApp Store portal | Soona | open |

## Follow-up Check

`curl -s -o /dev/null -w "%{http_code}" https://fairmark.trade/health` returns `200`, and the `fairmark-trade-proxy` Worker shows no `502` responses in Cloudflare analytics.

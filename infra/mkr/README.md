# FairMark Production Hosting (`mkr`)

The FairMark API runs on `mkr` (Hetzner `fsn1`, `142.132.235.25`), the Maikers Coolify control-plane host, as a standalone Docker Compose project outside Coolify. Cloudflare Tunnel publishes it; the host exposes no public port for FairMark.

## Layout on `mkr`

| Path | Purpose |
| --- | --- |
| `/opt/fairmark/docker-compose.yml` | Compose project `fairmark`: `fairmark-api` (built from `./api`, `mem_limit: 256m`, `127.0.0.1:8789`) and `fairmark-tunnel` (`cloudflare/cloudflared`, `mem_limit: 128m`) on network `fairmark-net` |
| `/opt/fairmark/api/` | Copy of [`apps/api`](../../apps/api) the image is built from |
| `/opt/fairmark/.env` | API secrets (CoinGecko key); never copied off the host |
| `/opt/fairmark/cloudflared/config.yml` | Tunnel ingress, mirrored in [`cloudflared/config.yml`](./cloudflared/config.yml) |
| `/opt/fairmark/cloudflared/<tunnel-id>.json` | Tunnel credentials; host only |

## Public Hostnames

| Hostname | Route |
| --- | --- |
| `fairmark.trade` | Cloudflare zone `fairmark.trade`, proxied `CNAME` → `678b3455-234c-479d-883b-2ff11bb6ed75.cfargotunnel.com` → `fairmark-api:8789` |
| `www.fairmark.trade` | Proxied `CNAME` → apex; dynamic redirect `301` to `https://fairmark.trade` (path and query kept) |
| `fairmark.chainsona.dev` | Legacy; kept live for `v1.0.0` installs and saved widget settings |
| `fairmark.maikers.com` | Legacy alias |

Zone `fairmark.trade` also has Always Use HTTPS on and keeps the Namecheap email-forwarding `MX`/`SPF` records.

## Access

SSH as `root` on port `22` with the dedicated ops identity and pinned host key from the private Maikers ops directory (see `maikers-devops` Coolify operations notes). The `talos1` alias in `~/.ssh/config` (port `52977`) is stale.

## Change Tunnel Ingress

1. Edit [`cloudflared/config.yml`](./cloudflared/config.yml) here and commit it.
2. Back up the live file: `cp -p /opt/fairmark/cloudflared/config.yml /opt/fairmark/cloudflared/config.yml.bak-<date>`.
3. Write the new file as `config.yml.new` (owner `65532:65532`, mode `600`) and validate it:

   ```bash
   docker run --rm -v /opt/fairmark/cloudflared:/etc/cloudflared:ro cloudflare/cloudflared:latest \
     tunnel --config /etc/cloudflared/config.yml.new ingress validate
   ```

4. Move it over `config.yml`, then `docker restart fairmark-tunnel`. Connections re-register in about a second.

## Redeploy the API

```bash
docker tag fairmark-fairmark-api:latest fairmark-fairmark-api:rollback-<date>
# sync apps/api (without node_modules, dist, .env) to /opt/fairmark/api/
cd /opt/fairmark && docker compose build -q fairmark-api && docker compose up -d --no-deps fairmark-api
docker inspect -f '{{.State.Health.Status}}' fairmark-api   # expect healthy
```

Rollback: `docker tag fairmark-fairmark-api:rollback-<date> fairmark-fairmark-api:latest && docker compose up -d --no-deps fairmark-api`.

## Verify

```bash
for p in /health /api/widget/summary /privacy /terms /; do
  curl -s -o /dev/null -w "$p %{http_code}\n" "https://fairmark.trade$p"
done
curl -s -o /dev/null -w "%{http_code} %{redirect_url}\n" https://www.fairmark.trade/
```

Expected: `200` for every path, and `301 https://fairmark.trade/` for `www`.

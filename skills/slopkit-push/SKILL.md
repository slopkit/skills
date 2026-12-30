---
name: slopkit-push
description: Use when working on SlopKit Push deploys — deploy.nix, the GitLab catalog component slopkit/push/deploy, flake.nix push input, dockerfile vs static apps, app.components, extraDomains, k3s/kubenix/Traefik/cert-manager, local e2e VM, or Roast/Hurl/Clown/site production deploys.
license: EUPL-1.2
---

# SlopKit Push

Nix + Kubenix + k3s. Apps declare `deploy.nix`; CI builds (dockerfile) or copies files (static) and applies manifests.

Repo: GitLab `slopkit/push` (local clone often `deployer`). Canonical options: `modules/app.nix`. Checkout wins if this skill drifts.

Public names (not repo/k8s names): **Clown** (`clown.slopkit.dev`, legacy `ui.slopkit.dev`, repo `slopkit/ui`), **Roast**, **Hurl** (`slopkit/hurl`). Hub: `slopkit.dev` (`slopkit/site`).

## Pipeline

`deploy.nix` → Kubenix YAML → kubectl onto k3s (agentix or local VM). Dockerfile apps: podman build, then registry push or k3s import. Static apps: S3Bucket (`website = true`) on Garage, files uploaded with rclone; `static-nginx` keeps pinned `nginx:1.27.4-alpine` and a content PVC. Ingress: Traefik + cert-manager ClusterIssuer `default`. Static S3 Ingress lives in the `garage` namespace and targets the Garage website port.

Catalog job prefetches `slopkit/push` at the component ref (`@main`) and runs `ci/deploy.sh`. Target (first match): `DEPLOY_HOST` + SSH key → host kubeconfig. `KUBECONFIG` / `DEPLOY_KUBECONFIG` count only on a runner without a host kubeconfig.

Production is the server **agentix** (kube context `agentix`), for projects in and outside the `slopkit` group: the one runner with the tags `nix` and `k8s`, `Nix Runner (agentix, instance)`, runs there and takes jobs of every project. An app that belongs on omega (context `default`) sets the component inputs `production: false` and `review: false` and runs `ci/deploy.sh` from a machine with omega's kubeconfig. Apps last deployed before agentix still run on omega; their next pipeline deploys to agentix, so plan their DNS record and data first.

## `deploy.nix`

`app.name` = namespace + prefix. In the Push monorepo it must match the flake package name.

| Field | Meaning |
| --- | --- |
| `type` | `"dockerfile"`, `"static"` (S3/Garage), or `"static-nginx"` (PVC+nginx) |
| `domain` | Hostname; `null` → `<name>.<rootDomain>` |
| `extraDomains` | Extra hostnames, same routes (static S3: 301 to primary via Middleware `garage-<name>-redirect-primary`); DNS records are not created |
| `env` | Attrset → Secret. `{ variables, ... }:` + `variables.NAME` for GitLab CI/CD (empty discovered values fail) |
| `components` | Named processes; `{}` = one process |
| `sso.enable` | Authelia on non-`localOnly` routes |
| `postgres.enable` | Database CR, instance `postgres-main` |
| `storage.enable` | PVC `fast-essential`, default `/data` |
| `staticPaths` | Paths relative to `deploy.nix`, uploaded to S3 or copied onto the content PVC |
| `contentRevision` | static-nginx PVC suffix (CI: `CI_COMMIT_SHORT_SHA`) |

Components: `dockerfile`, `image`, `port` (80), `prefix` (`["/"]`), `domain`, `extraDomains`, `localOnly`, `env`, `storage`, `healthPath` (`null` = no probes), `privileged` (`false`; sets container `securityContext.privileged`). No `domain` → share `app.domain`, split by `prefix`.

```nix
{ variables, ... }: {
  app = {
    name = "slopkit-roast";
    type = "dockerfile";
    domain = "roast.slopkit.dev";
    env.ADMIN_ENCRYPTION_KEY = variables.ADMIN_ENCRYPTION_KEY;
  };
}
```

List only fields this app uses: `name`, `type`, `domain` when it is not derived, then `staticPaths`, `env`, `sso`, `postgres`, `storage`, `extraDomains`, or `components` when those apply.

Set `resources` or `replicas` when the user named CPU, memory, or replica count, or the process is documented as heavy or needs more than one replica. Defaults: CPU/memory omitted (`null`), `replicas = 1`. Another landing's `100m` / `128Mi` / `replicas = 1` is not a requirement.

Multi-process: `apps/example-web` (`frontend` `/` + `backend` `/api`). Static: `type = "static"; staticPaths = [ "index.html" ];`. Old nginx+PVC: `type = "static-nginx"`.

## Consumer repo

```nix
# flake.nix — input name `push` (CI evals the cloned Push flake; this is for local lib)
{
  inputs.push.url = "git+https://gitlab.techtailors.net/slopkit/push?ref=main";
  inputs.nixpkgs.follows = "push/nixpkgs";
  outputs = { push, ... }: { lib.x86_64-linux = push.lib.x86_64-linux; };
}
```

```yaml
# .gitlab-ci.yml — catalog only, never include: project:
include:
  - component: $CI_SERVER_FQDN/slopkit/push/deploy@main
    inputs:
      deploy_nix: deploy.nix
      push_root_domain: slopkit.dev
deploy:
  extends: .push:deploy
```

Always `@main`; no `latest` ref exists (tags are `1.2.x`). Allowlist the app on slopkit/push job tokens (or the `slopkit` group); outside the group: `glab api -X POST projects/292/job_token_scope/allowlist -H 'Content-Type: application/json' --input - <<<'{"target_project_id":<id>}'` (numeric id; the `slopkit%2Fpush` path form fails on POST). `.push:shell` tags `[nix]`; `.push:deploy` tags `[nix, k8s]`. Inputs: `deploy_nix`, `push_root_domain`, `push_project_path`, `container_runtime` (podman), `container_platform` (`linux/amd64`).

Dockerfile apps need `REGISTRY_PULL_USER` / `REGISTRY_PULL_PASSWORD`: job tokens die with the pipeline, and later pulls fail. The `slopkit` group sets both, to a deploy token that also writes. A project outside the group sets both itself, to its own deploy token with `read_registry`. `ci/registry-login.sh` would upload with that token too (`requested access to the resource is denied`), so let both jobs upload with the job's token:

```yaml
deploy:
  variables: &upload
    REGISTRY_PUSH_USER: $CI_REGISTRY_USER
    REGISTRY_PUSH_PASSWORD: $CI_REGISTRY_PASSWORD
    # Jobs on the runner share one login file; another deploy can replace this login.
    REGISTRY_AUTH_FILE: $CI_PROJECT_DIR/.registry-auth.json
deploy_review:
  variables: *upload
```

Always `CONTAINER_PLATFORM=linux/amd64` on the x86_64 VM.

Cancel running GitLab pipelines on the project before pushing CI fixes (all deploys share the agentix runner).

## One-VM installs

For a product other people run themselves: a public `vm.nix` (same `app` format plus `app.vm`), separate from `deploy.nix`, which holds private domains and tenants. `ci/vm-files.sh` turns it into a signed apt repository with the package `slopkit-<name>`, `install.sh`, `cloud-init.yaml` and the cloud templates. VMs update daily from the published files, so merging a changed `vm.nix` reaches every installed VM. Read "One-VM installs" in Push `docs/guide.md` first. Examples: `slopkit/rig-website` (container), `slopkit/hunt-website` (Cram binary through `components.<name>.cram`).

- **Build order** in the static site's `build.command`: `vm-files.sh vm.nix public/vm`, then delete the key file (`$CRAM_RELEASE_KEY`), then `bun install` and the site build. npm packages run code, so the key is gone before they do.
- **Key**: `CRAM_RELEASE_KEY` is a protected file variable of the `slopkit` group, shared with Cram releases. Commit its public half as `vm-keyring.gpg` next to `vm.nix`; copy the file from `rig-website`. Installed VMs trust only that key, so ask the user before replacing it.
- `vm.baseUrl` is the public URL of the published directory. `cors.enable = true` lets the Azure portal read its template.
- `variables.NAME` is filled on the VM: declare `app.vm.secrets.NAME.from` as `"generate"` or `"ask"`. `variables.SLOPKIT_HOST` is the VM's address.
- Set `healthPath`: with it, a release that hangs or answers with errors is undone; without it, only a crash is.
- Debian packages go in `vm.packages`. `vm.setup` runs inside a package upgrade, where apt is locked.
- `postgres`, `objectStorage`, `sso`, `replicas`, `resources`, `domain` and static apps are errors there.
- Check a change with Push's `test/vm-install.sh <vm.nix> <path>` (KVM); a change to Push itself also with `test/vm-update.sh` and `test/vm-package.sh`.

## Ingress / local URLs

`ingressClassName: traefik`. Public path: Cloudflare proxied A record -> Traefik on agentix. Cloudflare connects to port 80 for `slopkit.dev`, `wito.dev` and `podule.dev` names (SSL **Flexible**) and to 443 for `wsosnowski.pl` names. Prod TLS: ClusterIssuer **`default`**, one Cloudflare dns01 solver for `slopkit.dev`, `wito.dev`, `wsosnowski.pl`.

DNS for a new name, `extraDomains` included (push creates no records):

- One label under `slopkit.dev`: nothing to do, a wildcard record leads to agentix.
- `wito.dev`, `wsosnowski.pl`, `podule.dev`: add a proxied A record with agentix's public IP. `s3.slopkit.dev` is DNS-only, so it shows that IP: `curl -s -H 'accept: application/dns-json' 'https://cloudflare-dns.com/dns-query?name=s3.slopkit.dev&type=A'`.
- `techtailors.net`: pick another zone. Its wildcard leads to omega, and agentix has no certificate solver for it.

Check a new name from outside the home network: inside it, every `wsosnowski.pl` and `techtailors.net` name resolves to omega.

New root domain checklist (push does none of it): Cloudflare zone SSL mode Flexible (new zones default to Full); the A records above; root domain in `acme.dnsZones` in nix-configs `kubenix/clusters/agentix.nix` with `cloudflare-api` token DNS edit on that zone (`./reload-service.sh agentix-cluster-issuer`, check `./result` is fresh). Local nip.io: pin Traefik entrypoint **`web`**. Do **not** pin `websecure`-only in prod.

SSO (`app.sso.enable`): `*.slopkit.dev` / `*.wito.dev` → `authelia-authelia-proto` + `sso-bridge-authz`; else `authelia-authelia`. `localOnly` → `traefik-lan-only`, no public DNS.

Local Host must be `*.127.0.0.1.nip.io` (e.g. `http://example.127.0.0.1.nip.io:18080/`). Bare `127.0.0.1:18080` 404s.

## Local e2e

devenv + `./test/e2e.sh` (zellij: e2e / VM logs / k9s). `--no-zellij` for one terminal. Defaults: `apps/example{,-static,-web}`; `DEPLOY_NIX` for one. VM stays up (`KEEP_VM=1`); `--stop-vm` / `--cleanup-only` to tear down. SSH: `test/state/ssh/id_ed25519`. Forwards: 2222, 18080, 18443, 16443 (remap host ports, don't drop). VM `KUBECONFIG=/etc/rancher/k3s/k3s.yaml`. Links: `/run/issue`. State: `test/state/`.

## Mistakes

- `app.name` ≠ flake package / namespace
- `exec format error` → `CONTAINER_PLATFORM=linux/amd64`
- Local 404 → missing nip.io Host
- Static S3 404 → Garage website Host must equal the bucket alias (`app.domain` or `<name>.<rootDomain>`); S3Instance `garage` must exist
- Ingress stuck → issuer `default`, no `websecure`-only pin
- Certificate never Ready, Order `no configured challenge solvers` → root domain missing from agentix's `dnsZones`
- Cloudflare 525 on HTTPS, HTTP 200, origin cert fine → new zone in SSL mode Full; set Flexible like the other zones (DNS-scoped token cannot; use the dashboard)
- extraDomain host 404 (Traefik log `middleware ... does not exist`) → kubernetescrd middleware refs are `<namespace>-<name>@kubernetescrd`
- Alias/apex unreachable from the internet → DNS record missing; add the proxied A record by hand
- Deploy green, public host 404 → its record leads to omega (CNAME to `flyio.wsosnowski.pl` or `gw.wito.dev`); replace it with the proxied A record
- Empty env → missing GitLab `variables.NAME`
- Clone fails → job-token allowlist
- ImagePullBackOff after CI → `REGISTRY_PULL_*` missing, the pod has the job's dead token
- LAN/SSO host on the internet → `localOnly` or `sso.enable` as intended
- `resources` / `replicas` copied from another app with no size or replica requirement

Read `modules/app.nix`, `templates/deploy/template.yml`, `ci/deploy.sh`, `apps/example*/deploy.nix`.

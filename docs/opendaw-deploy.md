# Deploying our openDAW fork as an installable PWA (Galaxy Tab Ultra)

Investigated 2026-12-19 from the local clone at `~/workspace/projects/opendaw-fork`
(fork of andremichelle/openDAW, AGPL-3.0). No fork files were modified for this report.

## TL;DR recommendation

**Build in GitHub Actions (adapted from upstream `deploy.yml`), host on Cloudflare Pages
(or Netlify), add a web app manifest + icons, and install from Chrome on the Tab Ultra
via "Add to Home screen / Install app".**

GitHub Pages is **not** suitable as-is: it cannot set the mandatory
COOP/COEP response headers, so `window.crossOriginIsolated` would be false and the app
refuses to boot (`packages/app/studio/src/main.ts` alerts "crossOriginIsolated must be enabled").
A service-worker header-injection hack (coi-serviceworker) exists but is fragile with
AudioWorklet/WASM workers; avoid it. Cloudflare Pages and Netlify both support custom
headers on free tiers and are the clean path.

## How the build works upstream

- Monorepo: npm workspaces (`packages/**`) + Turborepo; Rust crates compiled to WASM.
- Root `package.json`: Node `>=23` declared (upstream CI uses Node 22 and works),
  `npm@11.4.2`, scripts:
  - `npm run build` → `turbo build --output-logs=full` (builds every package incl. studio)
  - `npm run build-wasm` → WASM engine only
  - `npm run dev:studio` → Vite dev server for `@opendaw/app-studio` on port 8080
- Studio app (`packages/app/studio`, `@opendaw/app-studio`): `build` = `tsc && vite build`,
  output `packages/app/studio/dist/`. Vite 7, `vite-plugin-cross-origin-isolation`,
  `vite-plugin-compression` (brotli).
- The Rust/WASM engine (`@opendaw/studio-core-wasm`) is a build dependency via Turbo
  (`dependsOn: ["^build"]`). Building it needs: Rust stable + **nightly** with `rust-src`,
  `wasm32-unknown-unknown` target on both, and **binaryen** (wasm-opt). Upstream CI
  installs all of this; without it the studio still builds but the WASM engine is
  unavailable at runtime (per the `wasm-engine-assets` plugin comment in `vite.config.ts`).
- Upstream `.github/workflows/deploy.yml` is **manual dispatch only**, builds with
  `CI=true`, `BRANCH_NAME`, `VITE_WCLAP_ORIGIN=https://opendaw-plugins.studio`, then
  SFTPs to their server using secrets (`SFTP_*`, `DISCORD_WEBHOOK`, `ANTHROPIC_API_KEY`)
  and runs `deploy/run.ts`. We reuse the build half only; none of their secrets are needed.
  Their `scripts/fetch-sponsors.mjs` step (needs `GH_TOKEN`) can be dropped or kept with
  the default `GITHUB_TOKEN`.
- **Base-path gotcha:** in `vite.config.ts`, when `CI=true` the base becomes
  `/<env>/releases/<uuid>/` (their versioned-release layout). For our static host we must
  either build **without** `CI=true` (base `/`) or patch the config. Simplest: don't set
  `CI=true` in our workflow (note: GitHub Actions sets `CI=true` automatically, so
  explicitly override with `CI: "false"` in the build step env, or patch vite.config).
  Also assets are emitted with a per-build UUID in filenames, which is cache-friendly.

## Required headers (non-negotiable)

The app needs SharedArrayBuffer (AudioWorklet + WASM engine), which requires
cross-origin isolation. Dev/preview servers and upstream's Apache deploy all set:

```
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
Cross-Origin-Resource-Policy: cross-origin
```

`index.html` also carries COOP/COEP as `<meta http-equiv>`, but meta tags alone do not
reliably enable `crossOriginIsolated` for workers/WASM — real response headers are required.
Consequences of `require-corp`: every cross-origin subresource must send CORP/CORS headers
or it will be blocked. Keep everything same-origin where possible (fonts and assets already are).
Note `VITE_WCLAP_ORIGIN` points at upstream's plugin origin; leaving it unset/disabled is
safest for our fork until we host our own plugin origin.

Also needed from the host:
- HTTPS (required for PWA install, service workers, AudioWorklet, mic/MIDI permissions)
- SPA fallback: rewrite unknown paths to `/index.html` (the app is a SPA; dev server does
  this in the `spa` plugin). Careful not to rewrite real files (`.wasm`, `.js`, fonts).
- Correct MIME for `.wasm` (`application/wasm`) — standard on Cloudflare/Netlify.
- Long-cache immutable assets (UUID filenames), no-cache for `index.html`.

## PWA status today: not installable yet

There is **no** web app manifest, no install icons, and no app service worker in
`packages/app/studio` (the only service worker is `public/wclap-sw.js`, scoped to
`./wclap/` for plugins). `index.html` has `theme-color` and a (broken) 
`apple-mobile-web-app-capable` meta (`content="notranslate"`), but no
`<link rel="manifest">`. Upstream themselves list "PWA — fully installable, offline
support" as a wanted contribution, so we're building with the grain.

To make it installable on the Tab Ultra (Chrome/Android criteria):
1. Add `public/manifest.webmanifest`: `name`, `short_name`, `start_url: "/"`,
   `scope: "/"`, `display: "standalone"` (or `"fullscreen"` for a DAW),
   `orientation: "landscape"`, `background_color`/`theme_color` matching
   `hsl(200, 9%, 9%)`, and icons at 192px and 512px (plus a maskable 512).
   Existing `public/logo.png` / `favicon.svg` are starting points; generate PNG sizes.
2. Link the manifest in `index.html`, fix `mobile-web-app-capable` meta.
3. Add a service worker (e.g. `vite-plugin-pwa`/Workbox, or a small hand-rolled one)
   that precaches the app shell. **Caution:** the bundle is large (WASM engine, Monaco,
   ONNX runtime for stem separation). Precache selectively (shell + engine), runtime-cache
   the rest, and mind storage quotas. Offline is a nice-to-have; installability only needs
   manifest + icons + HTTPS (+ a fetch-handling SW for the install prompt on Chrome).
4. Ensure the SW doesn't break cross-origin isolation: serve SW and all cached responses
   with the COOP/COEP/CORP headers above.
5. On the tablet: open the URL in Chrome → ⋮ → "Install app". It then launches standalone,
   landscape, from the home screen. USB MIDI, mic recording, and file import work in
   Chrome on Android with the usual permission prompts.

## Hosting options compared

| Host | Custom headers | SPA fallback | Free tier fit | Verdict |
|---|---|---|---|---|
| **Cloudflare Pages** | `_headers` file | `_redirects` / SPA mode | Generous; 25 MiB per-file limit — check largest WASM/ONNX asset | **Recommended** |
| **Netlify** | `_headers` / `netlify.toml` | `_redirects` | 100 GB bandwidth/mo free | Good alternative |
| GitHub Pages | **None** | 404.html hack | Free | **Blocked**: no COOP/COEP → app won't boot |
| Vercel | `vercel.json` headers | rewrites | Hobby tier OK | Viable |
| Self-host (VPS/Apache/nginx) | Full control (upstream does Apache + `.htaccess` headers in `deploy/run.ts`) | Full control | Costs money/effort | Later if needed |

Watch file-size limits: if any single asset (ONNX runtime, models) exceeds the host's
per-file cap, options are excluding Neural Demux from our build or hosting that asset
elsewhere with CORP headers. Check `dist/` asset sizes after first CI build.

## Proposed pipeline (our fork)

1. New workflow in `luke8558548/openDAW` (needs Luke to add it — Muse's GitHub app
   cannot write `.github/workflows/*`, same limitation as before):
   checkout → Node 22/23 → Rust stable+nightly + wasm target + binaryen (copy upstream
   steps) → `npm ci` → build with `CI: "false"` (base `/`) →
   deploy `packages/app/studio/dist` to Cloudflare Pages
   (via `cloudflare/wrangler-action` or Pages Git integration).
2. Add `_headers` (COOP/COEP/CORP + cache rules) and `_redirects` (SPA fallback)
   to `packages/app/studio/public/` so they ship in `dist/`.
3. Add manifest + icons + service worker (fork code change, Muse can do this part).
4. Luke creates the free Cloudflare account, connects the repo (or provides an API token
   via secure setup), and installs the PWA on the Tab Ultra.

## Blockers needing Luke

1. **Add the GitHub Actions workflow file** to the fork (paste-in, one time) — Muse's
   GitHub permissions don't cover workflow files.
2. **Choose/create the host account** (Cloudflare Pages recommended) and connect the repo
   or supply a deploy token through the secure credential flow. No account = nowhere to deploy.
3. Optional later: custom domain; deciding whether to keep heavy features (Neural Demux/ONNX,
   WCLAP plugins) in the tablet build.

## Exact commands (reference)

Local dev (needs Node ≥22, Rust toolchains for WASM engine):
```sh
npm ci
npm run dev:studio        # Vite on http://localhost:8080 with COOP/COEP headers
```

Production build (as CI will run it):
```sh
npm ci
CI=false npm run build    # turbo build; studio output in packages/app/studio/dist
npx vite preview --host   # from packages/app/studio, serves dist with isolation headers
```

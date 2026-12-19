# Tablet DAW — next steps for Luke

## What happened
The Cloudflare Pages build failed. That was expected: Cloudflare's build
machines don't have the Rust/WebAssembly tools the DAW audio engine needs.
Nothing is broken and nothing was lost. The backup plan is ready:
**GitHub builds it (it has the tools), Cloudflare just hosts it.**

Good news: the GitHub build workflow you added has already run several
times, about 5 minutes each.

## Two small steps only you can do (about 5 minutes total)

### Step 1 — Update the build file in your fork
1. Open: https://github.com/luke8558548/openDAW/edit/main/.github/workflows/tablet-build.yml
2. Select everything in the editor and delete it.
3. Paste in the updated workflow from `docs/tablet-build-workflow.yml`
   in the Tablet-daw repo (Muse will paste it in chat for you).
4. Tap **Commit changes**, then **Commit changes** again.
   (There's also a duplicate `Tablet-build.yml` with a capital T — leave it
   for now, Muse will tidy up later. It just builds twice.)

### Step 2 — Give GitHub permission to deploy to Cloudflare
You need two values from Cloudflare, added as GitHub "secrets":

**A. Account ID**
1. Open dash.cloudflare.com and sign in.
2. Go to **Workers & Pages**. Your **Account ID** is shown on the right
   side of that page (or in the page URL). Copy it.

**B. API token**
1. In Cloudflare, tap your profile icon → **My Profile** → **API Tokens**.
2. Tap **Create Token**, choose the **Edit Cloudflare Workers** template
   (it includes Pages deploy permission), then **Continue to summary** →
   **Create Token**.
3. Copy the token. You only see it once.

**C. Add both to GitHub**
1. Open: https://github.com/luke8558548/openDAW/settings/secrets/actions
2. Tap **New repository secret**. Name: `CLOUDFLARE_ACCOUNT_ID`,
   paste the Account ID, tap **Add secret**.
3. Again: **New repository secret**. Name: `CLOUDFLARE_API_TOKEN`,
   paste the token, tap **Add secret**.

Never paste the token into chat — only into that GitHub secrets page.

## What Muse does after
- Watches the next build + deploy, fixes any errors.
- Confirms the live link (tablet-daw.pages.dev) loads on your Tab Ultra.
- Walks you through installing it to your home screen.
- Then back to making it simpler: tablet layout, keyboard, chord pads,
  sampled piano, Logic import.

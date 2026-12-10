# Security Policy

## Platform Security Posture

DigiShaala operates as a **zero-backend, static-edge architecture** served via Cloudflare Pages (`https://digishaala.in/`). Because no user passwords, session cookies, server databases, or write APIs are hosted by DigiShaala itself, the server-side attack surface is minimal.

HTTP edge headers enforced globally via [`_headers`](_headers):
- `X-Frame-Options: SAMEORIGIN` — prevents cross-origin clickjacking.
- `X-Content-Type-Options: nosniff` — blocks MIME-type sniffing.
- `Referrer-Policy: strict-origin-when-cross-origin` — limits cross-origin URL leakage.
- `Permissions-Policy: camera=(), microphone=(), geolocation=()` — disables unneeded sensitive browser APIs.
- `Cache-Control: no-cache` on HTML & portal routes — prevents stale script/content serving.

## Privacy & Repository Hygiene

- **No Secrets in Git:** Never commit API keys, OAuth tokens, `.env` files, personal passwords, or Cloudflare/Vercel credentials. (`.gitignore` explicitly blocks `.env` and `.vercel`).
- **Authorized Academic Telemetry Only:** Portal directories (`data.js`, `cpd-certificates-data.js`) contain institutional school codes, official educator CPD dispatch records, and public Adobe Express / certificate preview identifiers prepared strictly for authorized KVS/CBSE school lookup. Do not commit unredacted private student contact details or unapproved personal documents.

## Reporting a Vulnerability or Broken Route

If you discover:
- A broken redirect, missing CSP/security header, or exposed unintended asset
- An inaccurate or mismatched certificate/link mapping
- Any security issue affecting `digishaala.in`

Please open a repository issue (without posting sensitive screenshots/credentials) or contact the repository owner directly via GitHub (`@kushagrakushwah`).

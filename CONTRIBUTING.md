# Contributing to DigiShaala

Thank you for helping grow **DigiShaala** (`https://digishaala.in/`) for KVS and CBSE educators, students, and school leaders!

## Core Repository Rules

1. **Keep Student & Teacher/Principal Boundaries Strict:**  
   Never expose educator answer keys, evaluation spreadsheets, internal ID request workflows, or principal telemetry inside `/kvs/student/` or `/cbse/student/`.
2. **Maintain Zero-Flash Reliability:**  
   `/kvs/student/index.html`, `/kvs/teacher/index.html`, `/cbse/student/index.html`, and `/cbse/teacher/index.html` intentionally keep their CSS/JS inline so proxy caches cannot load mismatched bundles. Preserve clean escaping inside inline template/script literals.
3. **Preserve Synced Mirrors:**  
   If you update shared assets (`assets/cpd/*`, `downloads/*`, `assets/cpd-certificates-data.js`, `cbse/dcais-data.js`, `assets/guidebook/*`), keep every portal mirror synchronized as documented in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) and [`docs/OPERATIONS-RUNBOOK.md`](docs/OPERATIONS-RUNBOOK.md).
4. **Protect Binary Assets on Windows:**  
   Do not modify or remove `.gitattributes`. It ensures `.pdf`, `.png`, `.jpg`, `.xlsx`, and `.docx` files never undergo Windows CRLF conversion.
5. **Preserve Existing Relative Portability:**  
   Use relative paths (or root-relative `/kvs/...` / `/cbse/...` routes matching [`_redirects`](_redirects)) rather than hardcoding preview domains (`*.vercel.app`).

## Development & Pull Request Workflow

1. Create a feature branch from `main` (e.g., `feat/cpd-08-rollout` or `data/cert-batch-dec`).
2. Make focused edits following [`docs/OPERATIONS-RUNBOOK.md`](docs/OPERATIONS-RUNBOOK.md).
3. Test locally via an HTTP server (`python -m http.server 8080`) across both **English (`EN`)** and **Hindi (`HI`)** toggles where applicable.
4. Run the automated verification suite before pushing:
   ```bash
   python scripts/verify_portal.py
   ```
5. Open a Pull Request using [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) and confirm GitHub Actions CI passes cleanly.

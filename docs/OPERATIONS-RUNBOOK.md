# DigiShaala Operations & Maintenance Runbook

Standard Operating Procedures (SOPs) for maintaining, updating, verifying, and deploying **DigiShaala** cleanly when new courses launch, certificate batches arrive, or portal links change.

---

## 1. Updating or Activating a CPD Course (e.g., `CPD-08` -> `CPD-10`)

When a new Adobe Express course URL goes live:

1. **Locate module definitions** in all three educator portals so KVS, CBSE, and Bihar Board stay synchronized:
   - `kvs/teacher/index.html`
   - `cbse/teacher/index.html`
   - `biharboard/teacher/index.html`
2. Find the corresponding module object inside the inline `CPD_MODULES` array (for example `code: 'CPD-08'`).
3. Update:
   - `courseLink`: Replace with the published `https://new.express.adobe.com/...` URL.
   - `recordingLink`: Update Google Drive folder / video recording link if available.
   - `week1Assignment` / `week2Assignment`: Set Google Form submission links.
   - Update badge/pill text (e.g. changing `'CPD 1–7 Live'` badges and EN/HI subtitles if expanding live Series 2 coverage).
4. **Update/Regenerate Module Syllabus PDF** in **all four mirrored directories**:
   - `assets/cpd/<CODE>.pdf`
   - `kvs/teacher/assets/cpd/<CODE>.pdf`
   - `cbse/teacher/assets/cpd/<CODE>.pdf`
   - `biharboard/teacher/assets/cpd/<CODE>.pdf`
5. Run verification:
   ```bash
   python scripts/verify_portal.py
   ```
6. Update `CHANGELOG.md` and push to `main`.

---

## 2. Importing a New CPD Certificate Batch (`.xlsx` -> Portal)

When new Principal or Teacher CPD certificate sheets arrive in Excel format (`.xlsx` containing `Principal` and/or `Teacher` sheets):

1. Check required columns are present on both sheets (`Name`, `School / KV`, `KV Code`, `Region`, `CPD`, `Batch`, `Date`, `Certificate Link / Status`).
2. Run the automated compiler & mirror syncer (requires `openpyxl`):
   ```bash
   python scripts/build_certificates.py --xlsx "path/to/Principal_and_Teacher_CPD_Certificate.xlsx"
   ```
3. Verify the printed counts match the Excel totals (`principalTotal`, `principalIssued`, `teacherTotal`, `teacherIssued`, `teacherPending`).
4. This command automatically updates all three synced JS targets inside DigiShaala:
   - `assets/cpd-certificates-data.js`
   - `kvs/teacher/assets/cpd-certificates-data.js`
   - `kvs/principal/cpd-certificates-data.js`
5. If badge labels in `kvs/teacher/index.html` or `kvs/principal/index.html` hardcode a record count (such as `(11,614)`), update those UI counters to match the new batch total.
6. Verify everything passes cleanly:
   ```bash
   python scripts/verify_portal.py
   ```

---

## 3. Updating Synced Shared Assets (Guidebooks, Downloads, PDFs)

Remember that certain assets exist in both canonical top-level folders (`/assets/`, `/downloads/`) and sub-portal mirrors (`/kvs/teacher/assets/`, `/cbse/teacher/assets/`, etc.) for standalone portability:

- **Downloads (`*.xlsx`, `*.docx`, leadership PDFs):** Update in `downloads/`, `kvs/teacher/downloads/`, and `cbse/teacher/downloads/`.
- **Guidebook images (`*.png`):** Update across `assets/guidebook/`, `kvs/student/assets/guidebook/`, `kvs/teacher/assets/guidebook/`, `cbse/student/assets/guidebook/`, and `cbse/teacher/assets/guidebook/`.
- **DCAIS Data (`dcais-data.js`):** Update both `cbse/dcais-data.js` and `cbse/student/dcais-data.js`.

Always run `python scripts/verify_portal.py` afterward — it flags any mirror divergence automatically.

---

## 4. Pre-Push Quality Assurance Checklist

Before committing and pushing to `origin/main`:

```bash
# 1. Run full static verification (HTML scripts, standalone JS, asset refs, JSON, mirrors)
python scripts/verify_portal.py

# 2. Check Git status & ensure no unintended large temp files or broken line endings
git status
```

- All checks pass with **0 errors** (every `<script>` block syntax-checked via `node --check`).
- Windows binary assets (`.pdf`, `.png`, `.jpg`, `.xlsx`, `.docx`) remain binary-protected by `.gitattributes`.
- Clean working tree except intentional changes.

---

## 5. Deploying to Production (`digishaala.in`)

### Option A — Automated Git-Connected Cloudflare Pages (Recommended)
- Connect Cloudflare Pages directly to `kushagrakushwah/Digishaala` (`main` branch, root directory `/`, no build command required).
- Every push or merged PR triggers an instant global Cloudflare Edge rollout.

### Option B — Manual Direct Upload (`digishaala.zip`)
```bash
python scripts/verify_portal.py
python scripts/package_cloudflare.py --output ../digishaala.zip
```
`package_cloudflare.py` strips `.git/`, `.github/`, `docs/`, `scripts/`, `package.json`, `.editorconfig`, `.gitignore`, `.gitattributes`, and root `.md` guides so only clean runtime website files enter `digishaala.zip`, then validates archive integrity with Python's `zipfile.testzip()`.
Upload the resulting `digishaala.zip` in **Cloudflare Dashboard → Workers & Pages → `digishaala` → Create deployment**.

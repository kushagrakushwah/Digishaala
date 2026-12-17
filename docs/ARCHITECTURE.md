# DigiShaala Technical Architecture

This document explains how **DigiShaala** (`https://digishaala.in/`) is engineered for national K–12 scale with **zero backend servers**, **zero authentication bottlenecks**, **sub-second client-side querying**, and **strict boundary separation** between Student, Educator, and Principal portals.

---

## 1. System Topology & Routing Model

```mermaid
flowchart TB
    Internet(["Schools · Educators · Students · Regional Officers"])
    DNS["Cloudflare DNS & Edge SSL<br/>digishaala.in / www.digishaala.in"]
    Legacy["Legacy Vercel Hosts<br/>adobedash / adobeexpresseducation / cbse-dashboard.vercel.app"]

    subgraph CF["Cloudflare Pages Edge Runtime"]
        Headers["_headers<br/>CSP-safe Security Headers + no-cache HTML"]
        Redir["_redirects<br/>301 Trailing Slash · 302 Root Aliases · 200 Asset Rewrites"]
        Root["/index.html<br/>Three-Board Master Gateway"]

        subgraph KVS["KVS Stack (/kvs/)"]
            KHub["/kvs/index.html"]
            KStu["/kvs/student/index.html<br/>Self-contained + Inline JS/CSS"]
            KTch["/kvs/teacher/index.html<br/>Self-contained + cpd-certificates-data.js"]
            KPrn["/kvs/principal/<br/>index.html + app.js + styles.css + data.js (10.35 MB)<br/>+ cpd-certificates-data.js + Chart.js 4.4"]
        end

        subgraph CBSE["CBSE Stack (/cbse/)"]
            CHub["/cbse/index.html"]
            CStu["/cbse/student/index.html<br/>Self-contained + dcais-data.js"]
            CTch["/cbse/teacher/index.html<br/>Self-contained CPD 01-10 + DCAIS"]
        end

        subgraph BSEB["Bihar School Examination Board (/biharboard/)"]
            BH["/biharboard/index.html<br/>Seal Crimson & Gold Emblem"]
            BStu["/biharboard/student/index.html<br/>Monthly Challenges + Bootcamp"]
            BTch["/biharboard/teacher/index.html<br/>CPD 01-10 · Classroom · Bootcamp · Access"]
        end

        Shared["Shared Static Layer<br/>/assets/ · /downloads/ · /css/ · /js/ · /data/"]
    end

    Internet --> DNS --> CF
    Legacy -. "301 Permanent Redirects" .-> DNS
    Root --> KHub & CHub & BH
    KHub --> KStu & KTch & KPrn
    CHub --> CStu & CTch
    BH --> BStu & BTch
    CF --> Headers & Redir
    KTch & KPrn & CStu & BTch --> Shared
```

---

## 2. Three Architectural Generations Side by Side

Because DigiShaala grew iteratively from a single site to a multi-board ecosystem, **three complementary static-web patterns** coexist intentionally inside this repository:

| Pattern | Where Used | Why Chosen |
|---|---|---|
| **Gen 1: Modular Spectrum SPA** | Root `css/`, `js/`, `data/content.json` | Built cleanly for Adobe Spectrum styling and external bilingual `EN`/`HI` JSON localization during initial `Adobe-Dashboard` creation (`Sep 23, 2026`). Preserved as shared styles/reference layer. |
| **Gen 2: Atomic Self-Contained HTML Portals** | `/kvs/student/`, `/kvs/teacher/`, `/cbse/student/`, `/cbse/teacher/`, `/biharboard/student/`, `/biharboard/teacher/` | Defeats aggressive school proxy caches that serve mismatched `.html` and `.js`/`.css` versions. All layout CSS, bilingual dictionaries, curriculum arrays, and UI controllers compile inline inside one atomic HTML response while still referencing shared static images, PDFs, and large registries cleanly. |
| **Gen 3: Data-Backed Executive Analytics SPA** | `/kvs/principal/` (`index.html`, `styles.css`, `app.js`, `data.js`, `cpd-certificates-data.js`) | Separates the **10.35 MB** national school/faculty telemetry file (`data.js`) and **1.07 MB** CPD certificate registry (`cpd-certificates-data.js`) from UI controller logic (`app.js`), allowing independent data refreshes without rewriting analytics views. |

---

## 3. Data Layer & Compact Encoding Schemas

DigiShaala avoids live database dependencies on high-concurrency school rollouts by shipping **pre-compiled, versioned static JS data modules**:

### A. `kvs/principal/data.js` (`KVS_DATA`, ~10.35 MB)
Generated from official `Semi_Annual_Report.xlsx` telemetry:
- `NATIONAL_METRICS`: Aggregate totals (`totalTeachers: 37820`, `totalSchools: 1202`, `totalRegions: 25`, `cpdAttended: 36492`, `cpdCertified: 13622`, `dcaisSchools: 822`, `bootcampStudents: 1747`).
- `CPD_MODULES`: 6 Series 1 modules (`CPD 1`–`CPD 6`) with attended, certified, and conversion rate breakdowns.
- `TEACHER_CATEGORIES` (`PRT`, `TGT`, `PGT`, `HM`) & `TEACHER_SUBJECTS` (9 academic subject buckets).
- `DCAIS_STAGES` (`M1` through `M4`: 500 → 367 → 247 → 156 schools) + `DCAIS_SUMMARY` (16 summary entries) + `DCAIS_SCHOOLS` / `DCAIS_KV_DETAILS` (822 schools).
- `REGIONS`: All 25 KVS Regions nationwide.
- `SCHOOLS`: Keyed dictionary of **1,206** Kendriya Vidyalayas containing per-school KPIs and embedded `roster` arrays totaling **37,820 teacher rows**.

### B. `assets/cpd-certificates-data.js` (`window.CPD_CERTIFICATES_DATA`, ~1.07 MB)
Compiled via [`scripts/build_certificates.py`](../scripts/build_certificates.py) from `Principal_and_Teacher_CPD_Certificate.xlsx` covering **1,167 Principal** and **11,614 Teacher** rows across **730** and **849** KVs respectively.

To keep **12,781 certificate records** fast to download over school broadband without gzip delays (~1 MB raw instead of 4+ MB), rows use compact positional arrays and prefix-encoded URL tokens:

```text
Row Tuple: [name, branch, kvCode, region, cpdNumber, batchNumber, dateStr, urlToken]

urlToken Prefix Codec:
  "~<key>"  -> "https://portal.itscredible.com/i/preview?key=<key>"
  "@<idx>"  -> LINKS[idx] (Google Drive folder lookup)
  "!"       -> "" (Status: "Yet to Dispatch")
  ""        -> "" (Status: "Pending")
  "https…"  -> Direct URL verbatim
```

Exposed helpers: `window.CPD_CERTIFICATES_DATA.resolveUrl(tok)` and `resolveStatus(tok)`.

### C. `cbse/dcais-data.js` & `cbse/student/dcais-data.js` (`window.DCAIS_DATA`, ~158 KB)
Extracted and offline-cached from `aeskills.github.io/AIM` for instant rendering:
- `aimActivities`: **204** activities across 9 grade/medium keys (`Grade 3`–`5`: 32 each; `Grade 6`–`8`: 18 each; `Grade 6 (Hindi)`–`8 (Hindi)`: 18 each).
- `kaushalBodh`: **18** vocational project modules (`grade 6`, `grade 7`, `grade 8`: 6 each).
- `grades`: Grade metadata across 6 grades.

---

## 4. Cloudflare Edge Routing (`_redirects`) & Headers (`_headers`)

### Asset Rewrites & Canonicalization ([`_redirects`](../_redirects))
- **Status `200` Asset Rewrites:** Relative references such as `/kvs/teacher/assets/*`, `/cbse/teacher/assets/*`, `/biharboard/teacher/assets/*`, `/kvs/student/assets/*`, `/cbse/student/assets/*`, `/biharboard/student/assets/*`, `/kvs/teacher/downloads/*`, `/cbse/teacher/downloads/*`, and `/biharboard/teacher/downloads/*` resolve to canonical `/assets/*` and `/downloads/*` on Cloudflare Pages, while synced local mirror folders guarantee standalone portability outside Cloudflare Pages (e.g., local HTTP servers or alternate hosts).
- **Status `301` Clean URL Normalization:** Enforces trailing slashes (`/kvs` → `/kvs/`, `/cbse` → `/cbse/`, `/biharboard` → `/biharboard/`, and all portal subpaths), plus `/bseb/*`, `/bihar/*`, `/bihar-board/*` aliases -> `/biharboard/*`.
- **Cloudflare Subdomain Routing (`*.digishaala.in`):** Alongside board subpaths (`/kvs/`, `/cbse/`, `/biharboard/`), custom subdomains (`kvs.digishaala.in`, `cbse.digishaala.in`, `biharboard.digishaala.in` / `bseb.digishaala.in`) can be bound as custom domains in Cloudflare Pages with single-redirect rules mapping each subdomain root `/` -> `https://digishaala.in/<board>/$1`.
- **Status `302` Legacy Root Aliases:** Redirects `/student`, `/teacher`, `/principal` to `/kvs/student/`, `/kvs/teacher/`, `/kvs/principal/`.

### Security & Freshness Headers ([`_headers`](../_headers))
- Applies `X-Frame-Options: SAMEORIGIN`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, and restrictive `Permissions-Policy: camera=(), microphone=(), geolocation=()` across `/*`.
- Applies `Cache-Control: no-cache` on `/*.html`, `/kvs/*`, and `/cbse/*` so CPD launches, certificate batches, and form updates propagate immediately to every school browser.

---

## 5. Synced Mirror Layout

Several assets are mirrored intentionally across sub-portals so sub-portals operate both standalone and behind Cloudflare Pages:

| Shared Artifact | Synced Locations Inside `digishaala/` |
|---|---|
| `cpd-certificates-data.js` | `assets/`, `kvs/teacher/assets/`, `kvs/principal/` |
| `dcais-data.js` | `cbse/`, `cbse/student/` |
| `CPD-01.pdf` .. `CPD-10.pdf`, `CPD-L.pdf` | `assets/cpd/`, `kvs/teacher/assets/cpd/`, `cbse/teacher/assets/cpd/` |
| `CPD_Leadership_Presentation.pdf`, `CPD_Series_2_2026_4_Sessions.pdf` | `assets/`, `kvs/teacher/assets/`, `kvs/teacher/downloads/`, `cbse/teacher/assets/`, `cbse/teacher/downloads/` |
| Guidebook PNGs & Bootcamp JPGs | `assets/guidebook/`, `kvs/student/assets/`, `kvs/teacher/assets/`, `cbse/student/assets/`, `cbse/teacher/assets/` |
| Download Workbooks (`.xlsx`, `.docx`) | `downloads/`, `kvs/teacher/downloads/`, `cbse/teacher/downloads/` |

Use [`scripts/verify_portal.py`](../scripts/verify_portal.py) to check mirror hash parity before committing changes.

---

## 6. External Service Integrations

DigiShaala serves as a zero-login orchestration hub linking schools cleanly to verified external platforms:
- **Adobe Express for Education (`new.express.adobe.com` / `express.adobe.com`):** Published CPD courses, classroom remix templates, and generative AI exercises.
- **It's Credible (`portal.itscredible.com`):** Live verifiable certificate previews resolved dynamically from key tokens.
- **Google Forms & Drive (`forms.gle`, `docs.google.com`, `drive.google.com`):** Regional DCAIS Exam forms (15 regions), CPD assignment submissions, bootcamp submissions, textbook PDFs, and session recordings.
- **Articulate 360 (`360.eu.articulate.com`):** Interactive NIT Group B DCAIS E-Modules.
- **YouTube (`youtube.com`):** Bilingual English & Hindi walkthrough tutorials for students.
- **VisitorBadge (`api.visitorbadge.io`):** Lightweight real-time daily & cumulative portal visit telemetry badge.

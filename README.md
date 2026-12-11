<div align="center">

<!-- Adobe & DigiShaala Banner Mark -->
<svg width="64" height="64" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="DigiShaala Adobe Express Mark">
  <rect width="64" height="64" rx="16" fill="#FA0F00"/>
  <path d="M37.4 16H48V48L37.4 16ZM26.6 16H16V48L26.6 16ZM32 27.8L41.1 48H34.9L32.2 41.6H25.7L32 27.8Z" fill="#FFFFFF"/>
</svg>

# DigiShaala

**Three Boards. One Mission. Digital Education.**  
*The unified national portal platform for **Kendriya Vidyalaya Sangathan (KVS)**, **Central Board of Secondary Education (CBSE)**, and **Bihar School Examination Board (Bihar Board / BSEB)** under the **Adobe Express for Education** & **NEP 2020** initiative.*

[![Live Platform](https://img.shields.io/badge/Live%20Platform-digishaala.in-FA0F00?style=for-the-badge&logo=cloudflare&logoColor=white)](https://digishaala.in/)
[![Boards Covered](https://img.shields.io/badge/Education%20Boards-KVS%20%7C%20CBSE%20%7C%20Bihar%20Board-0d1b6e?style=for-the-badge)](#portal-directory)
[![NEP 2020 Aligned](https://img.shields.io/badge/Framework-NEP%202020-FFB300?style=for-the-badge&labelColor=1a1a2e)](#curriculum--programs)
[![Bilingual](https://img.shields.io/badge/Language-English%20%7C%20%E0%A4%B9%E0%A4%BF%E0%A4%82%E0%A4%A6%E0%A5%80-1B5E20?style=for-the-badge)](#portal-directory)
[![Edge Hosting](https://img.shields.io/badge/Hosted%20On-Cloudflare%20Pages-F38020?style=for-the-badge&logo=cloudflarepages&logoColor=white)](#deployment--hosting)
[![Zero Backend](https://img.shields.io/badge/Architecture-Zero--Backend%20Static%20Edge-1565C0?style=for-the-badge)](#architecture-at-a-glance)

[Portal Directory](#portal-directory) • [The Evolution Story](#from-one-adobe-site-to-digishaala) • [Telemetry & Scale](#verified-platform-scale) • [Architecture](#architecture-at-a-glance) • [Repository Tooling](#repository-tooling--workflows) • [Docs Suite](#documentation-suite)

</div>

---

## Our Mission

**DigiShaala** (`https://digishaala.in/`) transforms India's K–12 digital creativity ecosystem by giving **Students**, **Educators**, and **School Principals** across **KVS**, **CBSE**, and **Bihar Board (BSEB)** a single, zero-barrier, lightning-fast web platform — **100% free for schools** and aligned with the **National Education Policy (NEP 2020)** and **50-Hour Continuous Professional Development (CPD)** mandate.

What began as **a single static Adobe Express for Education dashboard** has evolved into a **unified multi-board national ecosystem**:
- **11 live route entry points** across **KVS** (`Student`, `Teacher`, `Principal`, `Hub`), **CBSE** (`Student`, `Teacher`, `Hub`), and **Bihar Board** (`Student`, `Teacher`, `Hub`) behind one global gateway.
- **Zero-backend, zero-login edge architecture** capable of serving entire schools simultaneously from Cloudflare's edge cache.
- **Full lifecycle integration** connecting **Adobe ID provisioning**, **Educator CPD training (Series 1 & 2 GenAI + Leadership)**, **Searchable Official CPD Certificates**, **DCAIS Classroom Curriculum & Interactive E-Modules**, **15 Regional Exam Forms**, **Autumn & Digital Innovation Bootcamps**, and **National/Regional/School Executive Analytics**.

---

## Verified Platform Scale

All core metrics below are directly grounded in the verified telemetry datasets checked into this repository ([`kvs/principal/data.js`](kvs/principal/data.js), [`assets/cpd-certificates-data.js`](assets/cpd-certificates-data.js), and [`cbse/dcais-data.js`](cbse/dcais-data.js)):

| Metric | Verified Scope | Backing Dataset / Portal |
|---|---|---|
| **KVS National Schools** | **1,206** Kendriya Vidyalayas across **25 Regions** | `kvs/principal/data.js` (`KVS_DATA.SCHOOLS`, `REGIONS`) |
| **KVS Mapped Teachers** | **37,820** faculty roster records indexed nationwide | `kvs/principal/data.js` (`NATIONAL_METRICS`, school `roster`) |
| **KVS CPD Training Telemetry** | **36,492** workshop attendance entries · **13,622** module completions tracked | `kvs/principal/data.js` (`NATIONAL_METRICS`, `CPD_MODULES`) |
| **CPD Certificate Registry** | **12,781** searchable records (**1,167** Principals across 730 KVs · **11,614** Teachers across 849 KVs, 10,394 dispatched) | `assets/cpd-certificates-data.js` (`Principal` & `Teacher` tabs) |
| **DCAIS Innovation Tracking** | **822** active KVS schools tracked across 4 stages (M1–M4) & **16** regional summaries | `kvs/principal/data.js` (`DCAIS_SCHOOLS`, `DCAIS_STAGES`) |
| **Student Bootcamp Cohort** | **1,747** summer bootcamp student records tracked | `kvs/principal/data.js` (`NATIONAL_METRICS.bootcampStudents`) |
| **CBSE & AIM Curriculum** | **222** structured activities (**Grades 3–5**, **Grades 6–8 EN & HI**, **Kaushal Bodh**) + **15 Regional Exam Forms** | `cbse/dcais-data.js` (`DCAIS_DATA`) |
| **Teacher CPD Framework** | **10 CPD Modules** (Series 1 `CPD 01–06` + Series 2 `CPD 07` Live GenAI, `08–10` upcoming) + **CPD Leadership (`CPD-L`)** | `kvs/teacher/index.html`, `cbse/teacher/index.html` |
| **Bundled Assets & Kits** | **43** PDFs (CPD syllabi & presentations), **130** guidebook/poster images, **17** Office docs (`Semi_Annual_Report.xlsx`, evaluation sheets, Answer Key `.docx`) | `assets/`, `downloads/`, synced per-portal mirrors |

---

## From One Adobe Site to DigiShaala

> Read the complete engineering chronicle in [**`docs/EVOLUTION.md`**](docs/EVOLUTION.md).

DigiShaala was not built overnight — it grew rapidly across **six distinct engineering phases** driven directly by real educator feedback, browser caching challenges at scale, principal oversight requirements, and national multi-board expansion:

```mermaid
flowchart LR
    P1["<b>Phase 1 · Sep 23, 2026</b><br/>Single Adobe Express Site<br/>(Adobe-Dashboard v1)<br/>Spectrum UI · content.json · EN/HI"]
    P2["<b>Phase 2 · Sep 23–28</b><br/>Isolated Self-Contained Portals<br/>Separate Student & Teacher sites<br/>Inline scripts · DCAIS Gr 6–8"]
    P3["<b>Phase 3 · Sep 29–Oct 5</b><br/>Curriculum & Vercel Scale<br/>adobedash.vercel.app<br/>6 CPD Modules · 15 Regions · ID Hub"]
    P4["<b>Phase 4 · Oct 9–16</b><br/>Principal Command Center<br/>kvspdashboard merged in<br/>25 Regions · 1,206 KVs · 37,820 Teachers"]
    P5["<b>Phase 5 · Oct 14–27</b><br/>Dual-Board Expansion<br/>cbse_dashboard + Bootcamp + CPD-L<br/>222 AIM Activities · Articulate E-Modules"]
    P6["<b>Phase 6 · Nov–Dec 2026</b><br/>Unified DigiShaala Platform<br/>digishaala.in on Cloudflare Edge<br/>CPD-07 GenAI · 12,781 CPD Certificates"]

    P1 --> P2 --> P3 --> P4 --> P5 --> P6
```

| Phase | Milestone | Origin Problem Solved | Key Evolution |
|---|---|---|---|
| **1** | **One Adobe Express Site** *(Sep 23, 2026)* | Scattered links across PDFs, Drive folders, Forms, and Adobe Express templates | Built the first enterprise **Adobe Express for Education** dashboard (`Adobe-Dashboard`, commit `0083d1f`) with **Adobe Spectrum** design tokens (`css/spectrum-tokens.css`), `EN`/`HI` bilingual support (`data/content.json`), and unified teacher + student views. |
| **2** | **Isolation & Zero-Flash Delivery** *(Sep 23–28, 2026)* | Students seeing teacher credentials/answer keys; institutional proxies/caches serving stale JS vs HTML | Physically split `/student/` and `/teacher/` (`f289a74`), bundled HTML/CSS/JS into **self-contained single-file portals** (`d5fc105`), added full **DCAIS** curriculum trees & 15 regional exam links, and eliminated hardcoded domains (`659e10d`). |
| **3** | **CPD Scale & Access Hub** *(Sep 29–Oct 5, 2026)* | Educators needing guided SSO/Adobe ID onboarding and structured 50-hr CPD progression | Deployed `adobedash` to Vercel (`9d64a34`), standardized **4-action CPD cards** (Course, Recording, Assignment 1, Assignment 2) across **CPD 01–06 + 4 upcoming slots**, and rebuilt **Section A** with **Find Teacher ID**, **ID Request**, and mobile/desktop walkthroughs. |
| **4** | **National Principal Command Center** *(Oct 9–16, 2026)* | Principals & Regional Officers lacked visibility into school adoption and drop-off between CPD 1 & 2 | Built `kvspdashboard` (`6cccca6` → `82f68eb`) grounded in `Semi Annual Report.xlsx` (**25 Regions, 1,206 KVs, 37,820 Teachers, 822 DCAIS schools**) with Chart.js visuals, Intervention Radar, CSV exports, & A4 print dossiers; integrated under `/principal/` (`f70d504`). |
| **5** | **CBSE Expansion & Interactive E-Modules** *(Oct 14–27, 2026)* | Extending the proven KVS digital transformation blueprint to CBSE schools & adding leadership tracks | Launched `cbse_dashboard` (`9a13d32` → `45d5f3f`) with **222** AIM curriculum activities (`cbse/dcais-data.js`), added **Autumn Bootcamp** & **CPD Leadership (`CPD-L`)**, interactive **Articulate 360 NIT Group B** e-modules, and Hindi/English tutorial videos. |
| **6** | **Unified `digishaala.in` + GenAI Series 2 & Certs** *(Nov–Dec 2026)* | Fragmented Vercel/GitHub URLs (`adobedash`, `cbse-dashboard`, `kvspdashboard`) hit quota/UX friction | Unified all KVS + CBSE portals under **`digishaala.in`** on **Cloudflare Pages** (`_redirects`, `_headers`, `301`/`302` legacy redirects), added real-time visit counters, launched **Series 2 GenAI `CPD-07`**, and published **12,781 Principal & Teacher CPD Certificates**. |

> **Living Heritage Inside This Repo:** Notice that the original v1 Spectrum architecture files ([`css/spectrum-tokens.css`](css/spectrum-tokens.css), [`css/components.css`](css/components.css), [`data/content.json`](data/content.json), [`js/data.js`](js/data.js)) still sit cleanly alongside the evolved self-contained v3 portals in [`kvs/`](kvs/) and [`cbse/`](cbse/) — preserving the complete lineage in one repository.

---

## Portal Directory

| Public Route (`digishaala.in`) | Portal Name | Target Audience | Key Capabilities & Modules | Entry File |
|---|---|---|---|---|
| **`/`** | **DigiShaala Master Gateway** | All Visitors | Interactive board selector (**KVS**, **CBSE** & **Bihar Board**), direct student/teacher/principal chips, NEP 2020 showcase | [`index.html`](index.html) |
| **`/kvs/`** | **KVS Digital Learning Hub** | KVS Community | Branded KVS gateway connecting Student Studio, Educator Hub, and Principal Dashboard | [`kvs/index.html`](kvs/index.html) |
| **`/kvs/student/`** | **KVS Student Creative Studio** | KVS Students (Grades 6–8+) | 12-Month Creative Activities, 3-Step Visual Workflow, DCAIS Interactive E-Modules, Mid-Term Exam, Autumn Bootcamp, How-To Videos, Badges | [`kvs/student/index.html`](kvs/student/index.html) |
| **`/kvs/teacher/`** | **KVS Educator Hub** | KVS Teachers | **Sections A–G + CERTS**: Access Hub, **CPD 01–10 (`CPD-07` Live)**, **CPD Leadership (`CPD-L`)**, DCAIS Resources, Classroom Worksheets (Gr 6–8), 15 Regional Exam Forms & Answer Key, Autumn Bootcamp, **11,614 Teacher CPD Certificates** | [`kvs/teacher/index.html`](kvs/teacher/index.html) |
| **`/kvs/principal/`** | **KVS Principal Command Center** | Principals, VPs & Regional Officers | **4 Command Tabs**: School Search & Overview (**25 Regions / 1,206 KVs / 37,820 Faculty**), CPD Analytics & Intervention Radar, DCAIS Telemetry (**822 Schools**), **Principal (`1,167`) & Teacher (`11,614`) CPD Certificates** | [`kvs/principal/index.html`](kvs/principal/index.html) |
| **`/cbse/`** | **CBSE Digital Learning Hub** | CBSE Community | Dual-card CBSE gateway highlighting NEP 2020 alignment & animated impact counters | [`cbse/index.html`](cbse/index.html) |
| **`/cbse/student/`** | **CBSE Student Creative Studio** | CBSE Students (Grades 3–8) | Monthly Creative Activities, **222 AIM Activities** across **Grades 3–5**, **Grades 6–8 EN & HI**, **Kaushal Bodh**, Weekly Modules, Interactive E-Modules, CBSE Digital Innovation Bootcamp | [`cbse/student/index.html`](cbse/student/index.html) |
| **`/cbse/teacher/`** | **Teacher CBSE Portal** | CBSE Teachers | 50-Hour CBSE CPD Framework (`CPD 01–10` with **`CPD-07` Live**), CPD Leadership, DCAIS Curriculum Monitor, Classroom Resources, 15 Regional Exam Forms & Answer Key, Bootcamp, Access Hub | [`cbse/teacher/index.html`](cbse/teacher/index.html) |
| **`/biharboard/`** *(aliases: `/bseb/`, `/bihar/`)* | **Bihar Board Digital Learning Hub** | Bihar Board Community | BSEB Seal Crimson & Gold hub with official seal emblem, connecting Student & Teacher workspaces *(non-DCAIS track)* | [`biharboard/index.html`](biharboard/index.html) |
| **`/biharboard/student/`** | **Bihar Board Student Portal** | Bihar Board Students | Bilingual EN/HI **12-Month Creative Challenges** (3-step workflow, November school toggle) & **Bihar Board Digital Innovation Bootcamp** | [`biharboard/student/index.html`](biharboard/student/index.html) |
| **`/biharboard/teacher/`** | **Bihar Board Teacher Portal** | Bihar Board Teachers | **CPD 01–10 (`CPD-07` Live)**, **CPD Leadership**, **Grades 6–8 Classroom Resources**, **Digital Innovation Bootcamp**, and **Access Management Hub** | [`biharboard/teacher/index.html`](biharboard/teacher/index.html) |
| Legacy & alias redirects | `/student`, `/teacher`, `/principal`, `/bseb/*` | Bookmarks & Subpaths | Clean `301`/`302` redirects mapped via [`_redirects`](_redirects) | [`_redirects`](_redirects) |

---

## Curriculum & Programs

### 1. Continuous Professional Development (`CPD`) — 50-Hour NEP 2020 Framework
- **Series 1 — Foundational (CPD 01 to CPD 06 · Level A & Level B, LIVE):**
  Covers NEP 2020 & SDG creativity (`CPD-01`), classroom lesson plans & calendars (`CPD-02`), Socio-Emotional Learning (`CPD-03`), formative assessments (`CPD-04`), core subject integration (`CPD-05`), and creative thinking + AI pedagogies (`CPD-06`), each paired with live Adobe Express course links, Google Drive recordings, and Assignment 1 & 2 forms.
- **CPD Leadership (`CPD-L`, LIVE):**
  Dedicated Principal & Academic Leader track featuring Leadership Framework & Vision Board 2028 assignment, interactive Leadership Dashboard preview, `CPD_Leadership_Presentation.pdf`, and official `CPD Resources 3` pack.
- **Series 2 — GenAI & Innovation (`CPD 07` LIVE · `CPD 08–10` Upcoming):**
  Launched **10 Dec 2026** with **`CPD-07`** (*Leveraging Creative Thinking and AI-Enabled Pedagogies to Enhance Classroom Learning Outcomes*, `1.0 hr`), followed by **`CPD-08`** (SEL 2.0), **`CPD-09`** (AI Foundations for Teachers), and **`CPD-10`** (Real-World Creative Projects), backed by `CPD_Series_2_2026_4_Sessions.pdf`.
- **Official CPD Certificate Directory:**
  **12,781 certificate records** (`1,167` Principals across `730` KVs + `11,614` Teachers across `849` KVs) searchable by name, 4-digit KV Code, region, module, and issue status directly in `/kvs/principal/` (Tab 4) and `/kvs/teacher/` (Section H).

### 2. DCAIS & AIM Digital Creativity Program
- **Curriculum Repository (`cbse/dcais-data.js`):** 32 activities per grade for Grades 3–5, 18 activities per grade for Grades 6–8 (both English & Hindi media), plus 6 Kaushal Bodh vocational skill projects per grade (`6–8`).
- **Interactive Learning:** Embedded **Articulate 360 (NIT Group B)** interactive e-module tabs, YouTube video masterclasses, and Adobe Express remix templates.
- **Assessment Ecosystem:** 15 Regional DCAIS Exam Google Forms, verified Sem-1 Answer Key (`SEM-1_DCAIS_ANSWER_KEY.docx`), and standardized KVS/CBSE Excel evaluation rubrics.

### 3. Bootcamps & Institutional Onboarding
- **Student Bootcamps:** KVS Autumn Bootcamp & CBSE Digital Innovation Bootcamp hubs with guided templates and project submission flows.
- **Access Management Hub (Section A):** Self-service onboarding guides (`adobe_id_login_setup.png`, `adobe_id_sso_profile.png`, `adobe_id_activation_success.png`, `adobe_mobile_app_guide.png`), Teacher ID lookup, and SSO troubleshooting.

---

## Architecture at a Glance

```mermaid
flowchart TB
    User(["Students · Teachers · Principals · Regional Officers"])
    Edge["Cloudflare Pages Global Edge<br/>_redirects (rewrites & 301/302) · _headers (security & no-cache HTML)"]
    GW["Master Gateway (/)<br/>index.html"]

    subgraph KVS["Kendriya Vidyalaya Sangathan (/kvs/)"]
        KH["Hub (/kvs/)"]
        KS["Student Studio (/kvs/student/)<br/>Self-contained HTML + Inline JS/CSS"]
        KT["Educator Hub (/kvs/teacher/)<br/>Self-contained + cpd-certificates-data.js"]
        KP["Principal Dashboard (/kvs/principal/)<br/>index.html + app.js + Chart.js + data.js (10.35 MB)"]
    end

    subgraph CBSE["Central Board of Secondary Education (/cbse/)"]
        CH["Hub (/cbse/)"]
        CS["Student CBSE (/cbse/student/)<br/>Self-contained + dcais-data.js"]
        CT["Teacher CBSE (/cbse/teacher/)<br/>Self-contained CPD 01-10 + DCAIS"]
    end

    subgraph BSEB["Bihar School Examination Board (/biharboard/)"]
        BH["Hub (/biharboard/)"]
        BS["Student BSEB (/biharboard/student/)<br/>Self-contained AIM + Bootcamp (Non-DCAIS)"]
        BT["Teacher BSEB (/biharboard/teacher/)<br/>Self-contained CPD 01-10 + Hub"]
    end

    subgraph Shared["Shared & Synced Static Layer"]
        Assets["assets/ & downloads/<br/>43 CPD PDFs · 130 PNG/JPG · 17 XLSX/DOCX<br/>cpd-certificates-data.js (1.07 MB)"]
        Ext["External Integrations<br/>Adobe Express · Google Drive/Forms · YouTube · Articulate 360"]
    end

    User --> Edge --> GW
    GW --> KH & CH & BH
    KH --> KS & KT & KP
    CH --> CS & CT
    BH --> BS & BT
    KT & KP & CS & CT & BS & BT --> Assets
    KS & KT & CS & CT & BS & BT --> Ext
```

### Core Engineering Design Principles
1. **Zero Backend, Zero Auth Bottleneck:** Runs entirely on static files and pre-compiled JS/JSON datasets so 1,000+ concurrent school sessions cannot overwhelm an origin server or hit database rate limits.
2. **Self-Contained Zero-Flash Critical Portals:** Major Student and Teacher portals embed verified CSS and JS inline so strict school firewalls or aggressive proxy caches never pair an updated HTML shell with stale JS bundles.
3. **100% Relative & Portable Paths + Cloudflare Rewrites:** [`_redirects`](_redirects) maps per-portal relative asset paths (`/kvs/teacher/assets/*`, `/cbse/teacher/downloads/*`, etc.) to `/assets/*` and `/downloads/*`, while synced copies preserve identical behavior over standalone subpaths, `file://`, and Vercel previews.
4. **Harden Once in [`_headers`](_headers):** Sets `X-Frame-Options: SAMEORIGIN`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`, and `Cache-Control: no-cache` on HTML/portal routes so new CPD launches and certificate batches appear immediately.

---

## Repository Structure

```text
Digishaala/
├── .github/                        # GitHub Actions CI + Issue/PR templates
│   ├── workflows/ci.yml            # Automated HTML/JS syntax, JSON, & link QA
│   ├── ISSUE_TEMPLATE/             # Structured forms for CPD, Certs, & Bugs
│   └── PULL_REQUEST_TEMPLATE.md
├── docs/                           # Deep documentation suite & impact deck
│   ├── EVOLUTION.md                # Full timeline from 1 Adobe site to DigiShaala
│   ├── ARCHITECTURE.md             # Technical architecture, routing, & data schemas
│   ├── PORTAL-CATALOG.md           # Every portal, section, tab, CPD & DCAIS catalog
│   ├── OPERATIONS-RUNBOOK.md       # SOPs for CPD updates, Cert imports, & deploys
│   ├── DigiShaala_Need_of_Digital_India.pptx  # 6-slide Digital India showcase deck
│   └── DigiShaala_Need_of_Digital_India.pdf   # PDF copy of the 6-slide showcase deck
├── scripts/                        # Repository engineering & QA automation
│   ├── verify_portal.py            # Offline HTML/JS/asset/JSON/mirror verifier
│   ├── build_certificates.py       # Excel -> cpd-certificates-data.js compiler
│   └── package_cloudflare.py       # Builds clean deployment zip (excludes .git/docs)
├── assets/                         # Shared images, 43 CPD PDFs, & cert dataset
├── downloads/                      # Shared XLSX/DOCX official templates & reports
├── kvs/                            # KVS Hub, Student, Teacher, & Principal portals
├── cbse/                           # CBSE Hub, Student, & Teacher portals
├── biharboard/                     # Bihar Board (BSEB) Hub, Student, & Teacher portals
├── css/, js/, data/                # Original Adobe Spectrum v1 gateway architecture
├── index.html & 404.html           # DigiShaala Master Gateway & branded 404
├── _redirects & _headers           # Cloudflare Pages routing & security headers
├── package.json                    # Convenience npm wrappers (verify, package, preview)
├── .gitattributes                  # Binary protection for PDFs/Office/images
├── CHANGELOG.md · CONTRIBUTING.md · SECURITY.md · README.md
```

---

## Quick Start (Local Preview)

Clone the repository and serve it with **any static HTTP server** (required for relative root `/kvs/`, `/cbse/`, and JSON fetch routes):

```bash
git clone https://github.com/kushagrakushwah/Digishaala.git
cd Digishaala

# Option 1: Python (Zero dependencies)
python -m http.server 8080

# Option 2: npm script
npm run preview
```

Open **[http://localhost:8080/](http://localhost:8080/)** to launch the **DigiShaala Master Gateway**.

---

## Repository Tooling & Workflows

Everything a maintainer or contributor needs is built directly into [`scripts/`](scripts/) and [`package.json`](package.json):

| Command | Script | What It Does |
|---|---|---|
| `python scripts/verify_portal.py` | [`scripts/verify_portal.py`](scripts/verify_portal.py) | Verifies JSON validity (`data/content.json`), JS syntax (`node --check`) on every standalone `.js` and inline HTML `<script>` block, internal asset/PDF/download path resolution, `_redirects` targets, and synced mirror hash parity. |
| `python scripts/build_certificates.py --xlsx <file.xlsx>` | [`scripts/build_certificates.py`](scripts/build_certificates.py) | Parses `Principal` and `Teacher` CPD certificate Excel sheets (`openpyxl`), compiles deterministic compact `cpd-certificates-data.js`, and syncs across all portal asset directories. |
| `python scripts/package_cloudflare.py` | [`scripts/package_cloudflare.py`](scripts/package_cloudflare.py) | Packages a clean production `digishaala.zip` outside the repo excluding `.git/`, `.github/`, `docs/`, `scripts/`, `*.md`, and dev configs, then validates the zip archive with `testzip()`. |
| GitHub Actions CI | [`.github/workflows/ci.yml`](.github/workflows/ci.yml) | Automatically runs `scripts/verify_portal.py` on every push and pull request targeting `main`. |

---

## Deployment & Hosting

- **Primary Production Host:** **Cloudflare Pages** (`https://digishaala.in/`) — unlimited static bandwidth, edge TLS, clean URL normalization via [`_redirects`](_redirects), and `no-cache` HTML policies via [`_headers`](_headers).
- **Two Ways to Deploy Updates:**
  1. **Git-Connected Cloudflare Pages (Recommended):** Connect Cloudflare Pages directly to `kushagrakushwah/Digishaala` (`main` branch, root directory `/`, empty build command) so merged PRs deploy automatically.
  2. **Direct Upload:** Run `python scripts/verify_portal.py && python scripts/package_cloudflare.py` and upload the generated clean `digishaala.zip` in the Cloudflare Pages dashboard.
- **Legacy Domain Continuity:** Earlier Vercel deployments (`cbse-dashboard.vercel.app`, `adobedash.vercel.app`, `adobeexpresseducation.vercel.app`) are configured with permanent redirects into their unified `https://digishaala.in/` destinations.

---

## Documentation Suite

| Guide | Purpose |
|---|---|
| [**`docs/EVOLUTION.md`**](docs/EVOLUTION.md) | The complete chronological journey from the first single Adobe Express site (`Sep 23, 2026`) through KVS/CBSE scale-up to `DigiShaala`. |
| [**`docs/ARCHITECTURE.md`**](docs/ARCHITECTURE.md) | System architecture, single-file self-containment rationale, data module specs, Cloudflare routing/headers, and mirror sync map. |
| [**`docs/PORTAL-CATALOG.md`**](docs/PORTAL-CATALOG.md) | Complete reference of all portals, tabs, CPD `01–10` + `CPD-L` syllabi, `222` DCAIS curriculum modules, exams, and downloads. |
| [**`docs/OPERATIONS-RUNBOOK.md`**](docs/OPERATIONS-RUNBOOK.md) | Step-by-step maintainer playbooks for adding CPD modules, importing Excel certificate batches, QA verification, and releasing. |
| [**`docs/DigiShaala_Need_of_Digital_India.pptx`**](docs/DigiShaala_Need_of_Digital_India.pptx) | 6-slide student-friendly presentation ([PDF copy](docs/DigiShaala_Need_of_Digital_India.pdf)) showcasing DigiShaala's `8.77k` weekly visitors, `258.55k` requests, and role in Digital India. |
| [**`CONTRIBUTING.md`**](CONTRIBUTING.md) | Standards for editing portals, keeping synced mirrors consistent, Windows binary `.gitattributes` hygiene, and PR workflow. |
| [**`CHANGELOG.md`**](CHANGELOG.md) | Release and milestone history across every major platform capability. |
| [**`SECURITY.md`**](SECURITY.md) | Security headers, data privacy boundaries, and vulnerability reporting policy. |

---

<div align="center">

Built for educators and students under **NEP 2020** • Powered by **Adobe Express for Education** × **KVS** × **CBSE** × **Bihar Board**  
**[digishaala.in](https://digishaala.in/)**

</div>

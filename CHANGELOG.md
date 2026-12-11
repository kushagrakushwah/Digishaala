# Changelog

All notable milestones, releases, and architectural evolutions of the **DigiShaala** platform (including its foundational predecessors `Adobe-Dashboard` / `adobedash`, `kvspdashboard`, and `cbse_dashboard`).

---

## [4.2.0] — 2026-12-11 (Bihar Board Portal Rollout)
### Added
- **Bihar Board Digital Learning Hub (`/biharboard/`, `/bseb/` aliases):** Added the **Bihar School Examination Board (BSEB)** Hub, Student Portal (`/biharboard/student/`), and Teacher Portal (`/biharboard/teacher/`) styled cleanly in the official seal Crimson, Maroon, Sandalwood Gold, and Earth Charcoal theme with `assets/bihar-board-logo.png`.
- **Clean Non-DCAIS Architecture:** Replicated the full CBSE Student (12-Month Creative Challenges + Innovation Bootcamp) & Teacher (CPD 01–10 with `CPD-07` Live, CPD Leadership, Grades 6–8 Classroom Worksheets, Bootcamp Mentorship, Access Management Hub) capabilities with zero DCAIS dependencies.
- **3-Board DigiShaala Master Gateway (`index.html`):** Upgraded master gateway from 2 boards to 3 boards (KVS, CBSE, Bihar Board) with responsive 3-column desktop grid, `/biharboard/` routes in `_redirects`, and automated verification rules in `scripts/verify_portal.py`.

## [4.1.0] — 2026-12-10 & 2026-12-11 (Repository & Engineering Suite + Series 2 Launch)
### Added
- **Engineering & Documentation Suite:** Added comprehensive mission chronicle (`docs/EVOLUTION.md`), technical architecture reference (`docs/ARCHITECTURE.md`), portal catalog (`docs/PORTAL-CATALOG.md`), operations runbook (`docs/OPERATIONS-RUNBOOK.md`), governance docs (`CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`), `.editorconfig`, `.gitattributes` binary protection, `package.json`, automated QA verifier (`scripts/verify_portal.py`), Excel certificate compiler (`scripts/build_certificates.py`), Cloudflare packager (`scripts/package_cloudflare.py`), GitHub Actions CI, and structured issue/PR templates.
- **CPD-07 Series 2 GenAI Live Rollout:** Activated **Lesson 1 (`CPD-07`)** (*Leveraging Creative Thinking and AI-Enabled Pedagogies to Enhance Classroom Learning Outcomes*) across KVS & CBSE Educator portals and regenerated `CPD-07.pdf` across all asset mirrors.
- **Principal & Teacher CPD Certificate Registry (`12,781` Records):** Compiled `1,167` Principal records (730 KVs, 100% issued) and `11,614` Teacher records (849 KVs, 10,394 issued) into `assets/cpd-certificates-data.js`; added `Tab 4: CPD Certificates` to KVS Principal Dashboard and `Section H` to KVS Educator Hub.

## [4.0.0] — Unified DigiShaala Platform Launch (`digishaala.in`)
### Added
- **Unified Master Gateway (`index.html`):** Dual-board entry connecting **KVS Digital Learning Hub** (`/kvs/`) and **CBSE Digital Learning Hub** (`/cbse/`).
- **Cloudflare Pages Edge Optimization (`_redirects`, `_headers`):** Relative asset rewrites, trailing-slash normalization (`301`), legacy route aliases (`302`), security headers (`SAMEORIGIN`, `nosniff`), and HTML `no-cache` policies.
- **Branded `404.html`** fallback for graceful unmatched route handling.

## [3.2.0] — 2026-11-05 to 2026-11-25 (Interactive DCAIS & Telemetry)
### Added
- **DCAIS Interactive E-Module Tab & Video Masterclasses** in KVS & CBSE Student Portals (`4b987e9`, `d718075`).
- **3-Step Visual Student Activity Flow** (`a1a9b26`, `5870c08`).
- **Real-Time Visit Counters** integrated into portal footers (`3651c4f`, `cbff73b`, `da5b518`).
- Expanded regional DCAIS exam coverage with **Mumbai, Kolkata, Raipur, and Ahmedabad** (`5bb965e`, `b1d6a3c`) totaling **15 Regional Exam Forms**.

## [3.1.0] — 2026-10-21 to 2026-10-27 (CBSE Expansion & Articulate E-Modules)
### Added
- **CBSE Educator & Student Portals** (`9a13d32` → `45d5f3f`) powered by **222** AIM DCAIS activities (`cbse/dcais-data.js`) spanning Grades 3–5, Grades 6–8 English & Hindi, and Kaushal Bodh.
- **Articulate 360 NIT Group B** E-Module integration and **18 Guidebook visual cards** (`86c25c5`).
- **Monthly Student Toggle:** Differentiated **Existing Schools (Childhood Memories)** and **New Schools (My Childhood Dreams)** with EN/HI YouTube walkthroughs (`754feca`, `4a94e31`, `d9b3021`).

## [3.0.0] — 2026-10-09 to 2026-10-16 (KVS Principal Command Center, Leadership & Bootcamp)
### Added
- **KVS Principal Dashboard (`kvspdashboard` merged under `/kvs/principal/`):** Stepped Region -> KV Code gateway indexing **25 Regions, 1,206 KVs, and 37,820 Teacher Roster records** from `Semi_Annual_Report.xlsx`, with Chart.js visualizations, Intervention Radar, DCAIS M1–M4 funnels (`822` schools), CSV exports, and A4 print dossiers.
- **CPD Leadership (`CPD-L`) Track** & **Autumn Bootcamp** student/educator hubs (`c3d03af`, `6257ede`).

## [2.0.0] — 2026-09-23 to 2026-10-08 (Self-Contained Portals, CPD 01–06 & Vercel Production)
### Added
- **Strict Student/Teacher Isolation & Self-Contained Zero-Flash Architecture** (`f289a74`, `d5fc105`).
- **Standardized 4-Action CPD Curriculum (`CPD 01–06` + 4 upcoming Series 2 slots)** (`2cc3e62`, `c2dd546`, `7fdbec6`).
- **Access Management Hub (`Section A`)** with SSO setup visuals & Teacher ID support (`d45dcde`).
- **Classroom Resources Drilldown (`Section D`)** backed by `Worksheets_Update.xlsx` (`96c7172`, `2c2a6b1`).

## [1.0.0] — 2026-09-23 (Genesis: Single Adobe Express Dashboard)
### Added
- Initial **Adobe Express for Education** enterprise gateway (`Adobe-Dashboard`, commit `0083d1f`) built with Adobe Spectrum tokens (`css/spectrum-tokens.css`), shared component CSS, and bilingual `EN`/`HI` JSON CMS (`data/content.json`).

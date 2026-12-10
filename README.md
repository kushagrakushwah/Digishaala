# Digishaala

Unified **DigiShaala** (`https://digishaala.in/`) web portal for **Kendriya Vidyalaya Sangathan (KVS)** and **Central Board of Secondary Education (CBSE)** under the **Adobe Express for Education** program.

## Portals & Structure

- `/` — DigiShaala Master Gateway (`index.html`)
- `/kvs/` — KVS Digital Learning Hub
  - `/kvs/student/` — KVS Student Creative Studio
  - `/kvs/teacher/` — KVS Educator Hub (CPD Modules 01–10 with CPD-07 Live, CPD Leadership, DCAIS, Bootcamp, Access Management, and Teacher CPD Certificates directory covering 11,614 records)
  - `/kvs/principal/` — KVS Principal Dashboard (School Search, CPD & DCAIS analytics, and Principal & Teacher CPD Certificates directory covering 1,167 Principal + 11,614 Teacher records)
- `/cbse/` — CBSE Digital Learning Hub
  - `/cbse/student/` — CBSE Student Creative Studio
  - `/cbse/teacher/` — Teacher CBSE Portal (CPD Modules 01–10 with CPD-07 Live, DCAIS, Classroom Resources, Exam, Bootcamp, Access Management)
- `_redirects` & `_headers` — Cloudflare Pages routing and caching configuration

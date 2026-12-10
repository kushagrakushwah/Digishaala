## Summary of Changes
<!-- Describe what portal route, CPD module, DCAIS resource, or dataset was updated and why. -->

## Type of Update
- [ ] CPD Course / Syllabus Update
- [ ] CPD Certificate Batch Refresh
- [ ] DCAIS Activity / Exam / Answer Key Update
- [ ] UI / EN-HI Localization Improvement
- [ ] Documentation / Tooling / Infrastructure

## Mandatory Pre-Merge Checklist
- [ ] Kept Student portals strictly isolated from Teacher credentials, exam answer keys, and Principal telemetry.
- [ ] Synchronized shared assets (`assets/`, `downloads/`, PDFs, `dcais-data.js`, `cpd-certificates-data.js`) across all portal mirrors.
- [ ] Tested locally via HTTP server (`python -m http.server 8080`) in both English and Hindi modes.
- [ ] Ran `python scripts/verify_portal.py` with **0 errors**.
- [ ] Updated `CHANGELOG.md` if user-facing capabilities changed.

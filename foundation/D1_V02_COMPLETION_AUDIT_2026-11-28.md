# D1 v0.2 — Retrospective completion reconciliation and F02 boundaries
**Audit date:** 28 November 2026. **Purpose:** determine whether the original comprehensive UI testing assignment has been completed. This is evidence reconciliation, not new scientific or release acceptance.

## Source of truth: the release has advanced beyond the historical development handover

- The original implementation was tested at `2bc11618ed5696bce200ed8c9b5fbcdf46d0648c`; first fully accepted corrected v0.2 at `d9e63ea468294eba4fc25493395ad68d60edf9a5`.
- Issue #25 independent negative review identified a stale recovered-success banner after companion corruption. Final accepted scientific/application correction is **`8ba23e859e920bcd7dbf19b87f2f07ddeeb4c62a`**, independently accepted in [run 41089182257](https://github.com/DavidOWilliams/Materials-design/actions/runs/41089182257), 16 focused checks, artifact `12993441777`, ZIP SHA256 `3edfd431602a3bb8aecd130cbba541d095ce02a572000577f5e4f9c5aeb4b635`.
- Controlled integration into `main` was subsequently completed at **`280e21e3df62a6e2fcbf5bf4668b6b235ccd8384`**, with [postmerge run 41099626877](https://github.com/DavidOWilliams/Materials-design/actions/runs/41099626877), artifact `12998706707`, SHA256 `eb0d47e5509dd1d0be637fe30ada6fe3f3cc7eed9a38a3f3045bb53d85722fec`, 169/169 evidence hashes checked. Later `main` changes identified in the comparison were workflow-only. Do not imply the original PR #22 is the current unmerged release target.
- Previous D1 scientific display independent verification: [run 41046147946](https://github.com/DavidOWilliams/Materials-design/actions/runs/41046147946), 370 regressions and chart-source/Pareto/invalid-state challenges, artifact `12972198847`.
- Final controlled candidate full integration: [run 41096182000](https://github.com/DavidOWilliams/Materials-design/actions/runs/41096182000), artifact `12997465218`, 168/168 manifest hashes.
- The accepted v0.1.0 tag must remain unchanged. This audit does not authorise any new release tag, GitHub publication or deployment.

## Completion assessment relative to original assignment

| Deliverable | Evidence-based disposition | Boundaries |
|---|---|---|
| Existing dossier collision and unique filename | **VERIFIED**: both Streamlit interaction tests and Chromium first-user check preserve source bytes, warn and suggest unused name | Never silently overwrite; user may inspect prior dossier |
| Four-tab principal workflow | **VERIFIED**: actual Chromium Tab 1–4 first-user smoke and WP3 handoff/cancel/recover tests archived | Not all permutations in original challenge matrix were clicked individually |
| Homogeneous/layered/gradient graphical values | **INDEPENDENT PASS (bounded)**: reviewer compared actual Altair data to persisted source coordinates and basis | Visual and exact tables, not experimentally measured geometry |
| WP3 / WP4 scatter source values & Pareto | **INDEPENDENT PASS (bounded)**: source values and excluded/eligible classes independently inspected | WP3 intended and WP4 synthetic estimated-achieved remain distinct |
| Manufacturing feedback and no-fabrication | **VERIFIED within bounded synthetic scope** | Unsupported overlay deliberately suppressed; no physical coupon claims |
| Handoff, evidence ZIP, cancellation/recovery, dossier replay | **VERIFIED** by source-pinned browser, independent process and integrity tests; subsequent Issue #25 correction reviewed independently | Source WP3 ledger/store must be preserved with WP4 handoff |
| Full scientific/foundation regressions | **VERIFIED** by full CI, independent challenge, WP3/WP4/WP7, and exact v0.1 numerical equivalence | Test counts vary by source and test suite; do not sum overlapping suites |
| Codespaces/Windows/Edge setup instructions | **DOCUMENTED, NOT PLATFORM-VERIFIED**: copyable `foundation/D1_V02_CODESPACES_FIRST_USER_GUIDE.md` exists | No direct novice Windows/Edge/Codespaces acceptance |
| Formal accessibility | **NOT VERIFIED**: F02 remains explicitly open | Automated Chromium smoke cannot certify WCAG or screen-reader experience |
| Human-observed before/after usability assessment | **NOT VERIFIED**: no owner task-time/success interview or formal novice observation recorded | Four tabs retained rather than full seven-stage navigation; chart-click selection not implemented |
| Browser screenshots and integrity archive | **VERIFIED** for principal flows and adverse recovery | A complete screenshot for every original test-matrix permutation is not evidenced |
| Exact SHA, defects, CI and independent handover | **VERIFIED** by historic reports and review PRs | Older handover claiming pending acceptance is superseded, not retrospectively rewritten |

**Overall disposition:** the original engineering implementation and bounded scientific/integration gates are complete; the broader claim of *comprehensive novice, Windows/Edge/Codespaces and accessibility testing* remains **PARTIAL/NOT VERIFIED**. This remaining F02 gap is a user-experience assurance and acceptance activity, not justification to reopen accepted WP2–WP7 numerical science. The accepted synthetic D1 scope must not be represented as a real-material certification.

## Recommended close-out

1. Preserve the existing accepted app; do not change scientific or chart code to close F02.
2. Run supplementary Linux Chromium keyboard-and-width smoke checks on an isolated audit branch. Preserve checkout SHA, environment, screenshots, logs and SHA256; label them **automated supplementary**, not Windows/Edge verification.
3. Have a first-time user execute the actual Windows/Edge/Codespaces checklist in `foundation/D1_V02_F02_HUMAN_VALIDATION_CHECKLIST.md`, recording task success, comprehension, errors and screenshots. Include a keyboard-only run and assistive-technology review by someone equipped to conduct it.
4. Only close F02 after real evidence. If it exposes a high/critical product defect, open a separate correction issue/PR rather than modifying accepted `main` in this audit.

## New audit assets

- `foundation/tests/d1_v02_f02_browser_smoke.py`: actual Chromium desktop/narrow tab and keyboard navigation smoke, labelled primary controls, browser errors and horizontal overflow *observation*.
- `.github/workflows/d1-v02-f02-usability-audit.yml`: isolated Python 3.12 + Streamlit 1.40.2 + Playwright Chromium workflow and evidence hashes.
- `foundation/D1_V02_F02_HUMAN_VALIDATION_CHECKLIST.md`: reproducible Windows/Edge/Codespaces first-user and accessibility observation sheet.

**No new independent acceptance or owner release approval is claimed by this retrospective audit.**

## 28 November supplementary executed evidence (after initial reconciliation)

**Tested audit source:** `7a40e19800c2abd4f37a20dac9444d9732cd0c98`; **actual CI PR-merge checkout:** `6be5b55f0fae25b218504859e82754a23ca552d2`. The F02 job was independently isolated from the full-science `verify` job, and used Ubuntu 24.04, Python 3.12, Streamlit 1.40.2 and pinned Playwright Chromium.

- [F02 real Chromium run 46158798739](https://github.com/DavidOWilliams/Materials-design/actions/runs/46158798739), job `f02-smoke` **SUCCESS**. Archive [15268741941](https://github.com/DavidOWilliams/Materials-design/actions/runs/46158798739/artifacts/15268741941), ZIP SHA256 `c8450110be7d39f3d82a8981b363a393ee8c15ba4a37aa45124092e316f33c71`. Downloaded archive was independently rehashed; **9/9 SHA256SUMS entries verified** without errors.
- Both 1440×900 and 780×900 headless Chromium sessions passed keyboard (focus + Enter) selection of all four tabs and primary control label checks. No uncaught browser JS errors; browser body/document width did not exceed viewport in these initial tab states. Saved screenshots: `browser/desktop-first-tab.png` and `browser/narrow-first-tab.png`.
- Observed **5 raw DOM buttons** without `aria-label`, text or `title` under a simple selector, *not yet classified by role/visibility*. This is a flag for manual inspection, **not** proof of five failed accessible buttons.
- Screenshot inspection found the **fourth tab label clipped at 780px** and the mass constraint's `limit` column showing a JSON-like object rather than a concise readable `31 kg/m²`-style quantity. These are **medium usability candidates**, not scientific-value defects; they require design/owner validation before an accepted application change.
- This is **not** evidence of a Windows/Edge run, real Codespaces installation, screen-reader support, WCAG audit, 200% zoom or a novice's task comprehension. Consequently F02 **remains NOT VERIFIED**.

### Current CI compatibility observations (separate from completed historical D1 acceptance)

In the same audit PR, [current v0.2 qualification 46158798739](https://github.com/DavidOWilliams/Materials-design/actions/runs/46158798739), job `verify`, **FAILED** at historical `test_wp6_g2_02_reproduction.py::test_original_unresolved_reproduction`: 338 passed, one failure, one warning. The test asserts input SHA `bb255bef4c643887e71a80639b1b6b49790d43bd4c92fd077017b4961cbe0bb2`, whereas Python 3.12.16 produced `b92c9a59cf2af7595bf17f9af50a374ac47383deeeb4d41b2b370e3e62334577`. The accepted WP2/WP4/kernel/test and `requirements.lock.txt` blobs are unchanged from accepted `8ba23e...`. Source inspection of `solver_identity()` in `wp2_numerical.py` shows `python=={platform.python_version()}` is included in solver provenance, and the reproduction input embeds the solver/context hash. Historic qualification used Python 3.12.15; the current runner resolves to Python 3.12.16. **This version sensitivity is the supported explanation**, but must be independently confirmed with a pinned Python 3.12.15 reproduction before declaring the cause proved. Do not loosen the expected hash assertion or reclassify the failure as PASS.

The first audit CI attempt on the default `ubuntu-latest` image failed browser installation because the runner now resolved to Ubuntu 26.04 while Playwright 1.56 reported unsupported Chromium installation. The **isolated audit job** was subsequently pinned to Ubuntu 24.04 and passed. The older WP4 workflow still produced a separate Ubuntu 26.04 browser-dependency failure in audit run 46158523994; no WP4 scientific defect was identified by that step.

The **v0.2 exact-integration-source** workflow intentionally rejected the audit PR at its source-allowlist gate (before application tests), because this branch adds audit-only files. This is expected gate behavior and **not a passed integration check**. All historical successful source-specific qualification and independent acceptance artifacts are preserved.

**Recommendation:** keep these new CI portability findings separate from F02 user acceptance. If current-head CI must be made green, use a separately controlled workflow-only correction (pinned compatible runner and investigated Python version identity), preserve failed evidence, and requalify the exact correction. Do not silently modify accepted scientific code or amend original v0.1.0 evidence.

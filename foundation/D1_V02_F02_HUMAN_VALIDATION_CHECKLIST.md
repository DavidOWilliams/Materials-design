# D1 v0.2 — F02 human validation record (Windows / Edge / GitHub Codespaces)

**Status:** BLANK EXECUTION RECORD; no human acceptance has been performed by creating this document. Use a copy per person and keep observed evidence. Do not interpret automated Chromium results as evidence for the fields below.

## Session identity and conditions

- Tester identifier (non-sensitive): __________________
- Date and local time: __________________
- Was this genuinely their first use of D1? Yes / No
- Windows edition: __________________
- Microsoft Edge version (Settings → About): __________________
- GitHub Codespace identifier (non-sensitive): __________________
- `git rev-parse HEAD`: __________________
- `python3.12 --version`: __________________
- `.venv-foundation/bin/python -m pip show streamlit`: __________________
- Screen width / zoom / keyboard-only or pointer: __________________
- Test workspace path: __________________ (use a new empty folder; never overwrite real dossiers)
- Screenshot and recording file names / SHA256: __________________

## Installation and browser launch (observe, do not coach unless tester stalls)

Open the Materials-design GitHub repository in Microsoft Edge; use **Code → Codespaces**. In the Codespaces terminal:

```bash
git status --short
git rev-parse HEAD
python3 --version
command -v python3.12
.venv-foundation/bin/python --version
.venv-foundation/bin/python -m pip check
PYTHONPATH=foundation .venv-foundation/bin/python -m streamlit run foundation/wp7_app.py --server.address 0.0.0.0 --server.port 8501
```

For a **new** Codespace, first follow `foundation/D1_V02_CODESPACES_FIRST_USER_GUIDE.md` for Python 3.12 and non-overwriting virtual environment setup. If a port is already bound, stop only the running test instance or start at 8502 and use the corresponding forwarded **Ports** link. Do not replace the system Python installation.

## Tasks (complete independently; record success/failure and observations for each)

| ID | Task stated to tester | Success? Y/N | Difficulty 1 easy–5 hard | Unprompted explanation / blocker / screenshot |
|---|---|---|---|---|
| F02-01 | Explain what D1 can and cannot establish scientifically | | | |
| F02-02 | Find and select the representative example scenario, constraints and units | | | |
| F02-03 | Create an immutable example dossier; explain what will be saved | | | |
| F02-04 | Repeat same filename, understand the warning, inspect existing evidence, then use a new filename | | | |
| F02-05 | Generate WP3 alternatives and identify one homogeneous, one layered and one gradient | | | |
| F02-06 | Read architecture graph plus exact constituent/position table without guessing values | | | |
| F02-07 | Explain eligible, excluded, infeasible and unresolved in WP3 intended-state context | | | |
| F02-08 | Interpret WP3 two-objective scatter, directions, units and Pareto vs actual source table | | | |
| F02-09 | Choose a supported A/B gradient and hand off into fresh WP4 dossier | | | |
| F02-10 | Explain why WP4 is a synthetic estimated-achieved state, not measured evidence | | | |
| F02-11 | Find manufacturing feedback and explain whether actual revision occurred or not | | | |
| F02-12 | Inspect WP4-only Pareto and describe a tradeoff without pooling it with WP3 | | | |
| F02-13 | Locate cancellation/checkpoint journal and recover safely | | | |
| F02-14 | Save/export evidence, restore a new immutable copy and replay it | | | |
| F02-15 | Restart app / open a new Edge session and reopen saved dossier | | | |
| F02-16 | Identify numerical qualification, provenance, raw JSON and downloadable evidence | | | |

Do **not** deliberately corrupt real retained scientific evidence. If testing corrupt provenance, make separate disposable copies and retain original SHA256 for comparison.

## Accessibility and legibility observations

Run an additional keyboard-only pass without mouse. Observe Tab / Shift+Tab / Enter / Space operation of tabs, buttons, candidate controls and expandable evidence. Check that focus is visibly discernible and tab order sensible.

At Edge zoom **100%**, **200%** and a narrower window, inspect whether tables, legends and labels remain readable, whether horizontal scrolling is discoverable, and whether controls or content overlap. Record actual viewport dimensions.

For colour-independent status, verify that eligible, excluded and unresolved designs have **written labels or shapes**, not colour alone. Inspect contrast manually, and if competent/available use an established WCAG testing tool. Record the tool/version and findings; do not claim WCAG conformance without a documented audit.

Assistive-tech review (if available): screen reader and version __________; label announcements __________; table navigability __________; chart interpretation alternatives __________; encountered blocking problems __________.

## Outcome and defect register

- Completed tasks: ____ / 16
- Tasks completed without prompting: ____ / 16
- Critical evidence integrity failures: ____
- High broken workflow failures: ____
- Medium clarity/accessibility issues: ____
- Low cosmetic issues: ____
- Sample task times (minutes): __________
- Remaining unfamiliar terms and suggested plain-language alternatives: __________
- Known gaps not exercised: __________
- Human reviewer decision: PASS / BLOCKED / NOT VERIFIED
- Reviewer and signoff date: __________

For every defect, record exact steps, expected/actual behaviour, severity, screenshot, commit SHA and impact on scientific interpretation; route fixes through an independently reviewed change, **not** silent edits to accepted `main`.

**Close F02 only after actual human/Edge/Codespaces/assistive-tech evidence covers the intended usage population.**

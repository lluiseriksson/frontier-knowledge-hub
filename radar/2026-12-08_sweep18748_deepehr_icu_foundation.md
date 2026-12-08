# Sweep #18748 — HarmoICU 47-Task Taxonomy, 384x PTRA Rotary Hierarchy & Stay/Type-Balanced SSL Objective (`arXiv:2612.09222`, Cycle #1631)

- **Date:** 2026-12-08
- **Paper:** *DeepEHR: An EHR foundation model for clinical decision-making in intensive care*, `arXiv:2612.09222` (`Clinical Foundation Models, Irregular Time Series & Intensive Care AI (cs.LG)`)
- **Contribution:** [#17481 — `contributions/2026-12-08_deepehr_icu_foundation/NOTE.md`](../contributions/2026-12-08_deepehr_icu_foundation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18778` | **Lemma ID:** `LEM-2026-12-08-333316990`
- **Verification:** **CLEAN PASS** — python -W error verify_deepehr_icu_foundation.py -> CHECKS=15/15, OVERALL: ALL PASS; lean -DwarningAsError=true DeepehrIcuFoundation.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `c8d2142d8e6a89f8f159d43a969c944356d80463bb1f079b482cc89ca747a3a1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact HarmoICU corpus & taxonomy audit: 420,830 ICU stays, >348M events across 8 datasets, and 3+42+2 = 47 evaluated tasks
Exact PTRA rotary dimension allocation audit (12 chronological + 20 continuous-time = 32 per head x 6 heads x 4 branches = 768) spanning 0.25h..96h (384x period range)
Exact stay- and observation-type-balanced negative log-likelihood verification eliminating high-frequency lab bias across mortality (86.62%), phenotyping (87.25%), and intervention (79.67%) tasks

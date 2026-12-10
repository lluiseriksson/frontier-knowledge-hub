# Sweep #25199 — Marton's Inner Bound for Covert Communications (`arXiv:2612.09981`, Cycle #2743)

- **Date:** 2026-12-09
- **Paper:** *Marton's Inner Bound for Covert Communications*, `arXiv:2612.09981` (`Information Theory, Covert Broadcast Communications (cs.IT)`)
- **Contribution:** [#22763 — `contributions/2026-12-09_covert_marton_inner_bound/NOTE.md`](../contributions/2026-12-09_covert_marton_inner_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25104` | **Verifier SHA-256:** `7de79cd996c5da56ee9e08d3c4fc38d3cad4ad1e529624d4f2cc04527b96a1b4`
- **Verification:** **CLEAN PASS** — `python -W error verify_covert_marton_bound.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CovertMartonInnerBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering product measures (n=1..5), eps^2 Neyman chi^2 covert divergences with tensorization, and Marton polytope bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including diffSqScaled_nonneg, mixProb_diff_exact, and tensorChi1Plus_prod_nonneg (ALL_ZERO_BAD)

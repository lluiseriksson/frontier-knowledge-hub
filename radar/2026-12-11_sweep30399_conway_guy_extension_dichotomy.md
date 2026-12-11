# Sweep #30399 — Two-Element Extension Dichotomy for Conway-Guy Tails and a Machine-Checked Classification for n = 11 (`arXiv:2612.17291`, Cycle #3493)

- **Date:** 2026-12-11
- **Paper:** *Two-Element Extension Dichotomy for Conway-Guy Tails and a Machine-Checked Classification for n = 11*, `arXiv:2612.17291` (`Discrete Mathematics (cs.DM); Logic in Computer Science (cs.LO); Combinatorics (math.CO); Number Theory (math.NT)`)
- **Contribution:** [#27248 — `contributions/2026-12-11_conway_guy_extension_dichotomy/NOTE.md`](../contributions/2026-12-11_conway_guy_extension_dichotomy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30304` | **Verifier SHA-256:** `720e42500c028ed3d6eb39299b784cc9b2617544ca385e3e1474c2b24546e544`
- **Verification:** **CLEAN PASS** — `python -W error verify_conway_guy_extension_dichotomy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ConwayGuyExtensionDichotomy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q additive combinatorics suites confirming 2048-subset sum-distinctness of S_11 and F(287), triangular transitions T(s), and 55/165 core bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including step_identity_algebra, swap_pair_sum_preserved, and lunnon_l_r_step_shift (ALL_ZERO_BAD)

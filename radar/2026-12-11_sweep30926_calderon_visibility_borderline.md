# Sweep #30926 — Revisiting the Borderline Between Visibility and Invisibility in the Calderón Problem (`arXiv:2612.17170`, Cycle #3575)

- **Date:** 2026-12-11
- **Paper:** *Revisiting the Borderline Between Visibility and Invisibility in the Calderón Problem*, `arXiv:2612.17170` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#27690 — `contributions/2026-12-11_calderon_visibility_borderline/NOTE.md`](../contributions/2026-12-11_calderon_visibility_borderline/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30386` | **Verifier SHA-256:** `1b74dca11506cbc43be753a0c458f1fa07c9e21c614fbbd7c00f0f51fa090977`
- **Verification:** **CLEAN PASS** — `python -W error verify_calderon_visibility_borderline.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CalderonVisibilityBorderline.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q inverse-PDE suites confirming sqrt(3) - 1 in (8/11, 11/15), disjointness from s*p < 1/2 invisibility, and uniform ellipticity
- Formalized 20 Init-only Lean 4.36.0 theorems including sqrt3_lower_bracket_19_11, polarization_quadratic_identity, and w12_below_w1n_for_n_ge_3 (ALL_ZERO_BAD)

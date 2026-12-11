# Revisiting the Borderline Between Visibility and Invisibility in the Calderón Problem (`arXiv:2612.17170`)

- **Cycle:** `#3575` | **Contrib:** `#27690` | **Sweep:** `#30926`
- **Opportunity ID:** `OPP-2026-12-11-30386`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_calderon_visibility_borderline.py`](./verify_calderon_visibility_borderline.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1b74dca11506cbc43be753a0c458f1fa07c9e21c614fbbd7c00f0f51fa090977`
- **Lean 4.36.0 Module:** [`CalderonVisibilityBorderline.lean`](./CalderonVisibilityBorderline.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies isotropic Calderon inverse-problem visibility vs invisibility regularity borderlines (thm:overview-counterexample, thm:overview-fractional, thm:overview-hlf): 19/11 < sqrt(3) < 26/15 bracket for s - n/p > sqrt(3) - 1, strict disjointness from s*p < 1/2, and DtN energy polarization.

- Verified 3 exact-Q inverse-PDE suites confirming sqrt(3) - 1 in (8/11, 11/15), disjointness from s*p < 1/2 invisibility, and uniform ellipticity
- Formalized 20 Init-only Lean 4.36.0 theorems including sqrt3_lower_bracket_19_11, polarization_quadratic_identity, and w12_below_w1n_for_n_ge_3 (ALL_ZERO_BAD)

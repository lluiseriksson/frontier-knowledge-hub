# Positivity of Hodge bundles and rigidity of modular morphisms in positive characteristic (`arXiv:2612.10067`)

- **Cycle:** `#2710` | **Contrib:** `#22315` | **Sweep:** `#24721`
- **Opportunity ID:** `OPP-2026-12-09-24626`
- **Domain:** `Algebraic Geometry & Number Theory, Modular Morphisms & Hodge Bundles (math.AG, math.NT)`
- **Python Verifier (`-W error`):** [`verify_hodge_arakelov.py`](./verify_hodge_arakelov.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=94f035417a65d8bb0254a98bd7628fceedf56947aa04b0af2ca506140e66947c`
- **Lean 4.36.0 Module:** [`lean/HodgeBundleArakelovRigidity.lean`](./lean/HodgeBundleArakelovRigidity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies logarithmic Arakelov inequality 2*deg <= g*(2*gC - 2 + D), self-dual Higgs splitting deg(E + E^vee) = 0, and puncture additivity.

- Verified 3 exact-Q suites covering 24 Arakelov inequalities, 25 self-dual Higgs slope cancellations, and 54 puncture-additive bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including arakelovNum_additive_pts, logEulerNeg_pos_genus_ge1, and selfDualDeg_zero (ALL_ZERO_BAD)

# Totally equimodular matrices: polarity and recognition (`arXiv:2612.08847`)

- **Cycle:** `#3184` | **Contrib:** `#25439` | **Sweep:** `#28310`
- **Opportunity ID:** `OPP-2026-12-10-28215`
- **Domain:** `Discrete Mathematics / Combinatorics (cs.DM; math.CO)`
- **Python Verifier (`-W error`):** [`verify_totally_equimodular_matrices.py`](./verify_totally_equimodular_matrices.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fa9bf7c3c063d3ead18f02b71c96516302f4901c88ee17fc0c2e20e9a2c6110f`
- **Lean 4.36.0 Module:** [`TotallyEquimodularMatrices.lean`](./TotallyEquimodularMatrices.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies totally equimodular equideterminant decomposition eqdet = 2^k = 2 prop:eqdet/eq:subsets, polarity inverse-transpose law eq:star, and eqdet(B)=1 TU equivalence on K_{2,2} lem:eqdet-one.

- Verified 3 exact matrix-minor suites confirming eqdet = {2} on 3x3 te-lace block, 1/2 polar dual equideterminants, and all-unimodular 3x4 C_4 incidence minors
- Formalized 20 Init-only Lean 4.36.0 theorems including hadamard_2x2_det_two, te_lace_3x3_det_neg_two, and tu_unit_determinant_minors (ALL_ZERO_BAD)

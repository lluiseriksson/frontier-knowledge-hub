# A Sharp Four-Point CAT(0)-Copositive Bound on the Petersen Graph and Its Conditional Consequence for Graph Tensor Rank (`arXiv:2612.10117`)

- **Cycle:** `#2689` | **Contrib:** `#21924` | **Sweep:** `#24255`
- **Opportunity ID:** `OPP-2026-12-09-24160`
- **Domain:** `Discrete Mathematics & Combinatorics, Petersen Tensor Rank (cs.DM, math.CO)`
- **Python Verifier (`-W error`):** [`verify_petersen_cat0_copositive.py`](./verify_petersen_cat0_copositive.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2e0cf625a24fe77367c60290d0374c393e80025dc731ecce990a7babc80fc24a`
- **Lean 4.36.0 Module:** [`lean/PetersenCat0Copositive.lean`](./lean/PetersenCat0Copositive.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exhaustive MaxCut(Petersen) = 12 < 49/4 CAT(0)-copositive bound, 1/8 + 1/12 cut weights = 1, and diameter-2 pseudometric.

- Verified 3 exact-integer/Q Petersen K(5,2) exhaustive MaxCut (12 < 49/4), balanced 4/8 + 6/12 cut weights, and CAT(0) 4-point checks
- Formalized 20 Init-only Lean 4.36.0 theorems including petersen_bound_gap_pos, sos_two_terms_nonneg, and lovasz_u_cp_hierarchy (ALL_ZERO_BAD)

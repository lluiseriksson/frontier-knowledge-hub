# Sweep #24255 — A Sharp Four-Point CAT(0)-Copositive Bound on the Petersen Graph and Its Conditional Consequence for Graph Tensor Rank (`arXiv:2612.10117`, Cycle #2689)

- **Date:** 2026-12-09
- **Paper:** *A Sharp Four-Point CAT(0)-Copositive Bound on the Petersen Graph and Its Conditional Consequence for Graph Tensor Rank*, `arXiv:2612.10117` (`Discrete Mathematics & Combinatorics, Petersen Tensor Rank (cs.DM, math.CO)`)
- **Contribution:** [#21924 — `contributions/2026-12-09_petersen_cat0_copositive/NOTE.md`](../contributions/2026-12-09_petersen_cat0_copositive/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24160` | **Verifier SHA-256:** `2e0cf625a24fe77367c60290d0374c393e80025dc731ecce990a7babc80fc24a`
- **Verification:** **CLEAN PASS** — `python -W error verify_petersen_cat0_copositive.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PetersenCat0Copositive.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-integer/Q Petersen K(5,2) exhaustive MaxCut (12 < 49/4), balanced 4/8 + 6/12 cut weights, and CAT(0) 4-point checks
- Formalized 20 Init-only Lean 4.36.0 theorems including petersen_bound_gap_pos, sos_two_terms_nonneg, and lovasz_u_cp_hierarchy (ALL_ZERO_BAD)

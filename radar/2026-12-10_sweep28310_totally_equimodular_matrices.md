# Sweep #28310 — Totally equimodular matrices: polarity and recognition (`arXiv:2612.08847`, Cycle #3184)

- **Date:** 2026-12-10
- **Paper:** *Totally equimodular matrices: polarity and recognition*, `arXiv:2612.08847` (`Discrete Mathematics / Combinatorics (cs.DM; math.CO)`)
- **Contribution:** [#25439 — `contributions/2026-12-10_totally_equimodular_matrices/NOTE.md`](../contributions/2026-12-10_totally_equimodular_matrices/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28215` | **Verifier SHA-256:** `fa9bf7c3c063d3ead18f02b71c96516302f4901c88ee17fc0c2e20e9a2c6110f`
- **Verification:** **CLEAN PASS** — `python -W error verify_totally_equimodular_matrices.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TotallyEquimodularMatrices.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact matrix-minor suites confirming eqdet = {2} on 3x3 te-lace block, 1/2 polar dual equideterminants, and all-unimodular 3x4 C_4 incidence minors
- Formalized 20 Init-only Lean 4.36.0 theorems including hadamard_2x2_det_two, te_lace_3x3_det_neg_two, and tu_unit_determinant_minors (ALL_ZERO_BAD)

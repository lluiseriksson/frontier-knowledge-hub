# Sweep #23721 — Wu classes, signatures and Dirac indices on spin^c manifolds (`arXiv:2612.10374`, Cycle #2600)

- **Date:** 2026-12-09
- **Paper:** *Wu classes, signatures and Dirac indices on spin^c manifolds*, `arXiv:2612.10374` (`Algebraic Topology & Differential Geometry (math.AT, math.DG)`)
- **Contribution:** [#21490 — `contributions/2026-12-09_wu_class_spinc_signature/NOTE.md`](../contributions/2026-12-09_wu_class_spinc_signature/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23626` | **Verifier SHA-256:** `b0573dcb9178af681a73fe44e69f325bed565ddd48ce59a7ab951b673487a3a6`
- **Verification:** **CLEAN PASS** — `python -W error verify_wu_class_spinc_signature.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WuClassSpincSignature.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-integer mod-8 congruence, disjoint-union bordism additivity, and Wu mod-2 characteristic square lift checks
- Formalized 20 Init-only Lean 4.36.0 theorems including sigma_mu_additive, sigma_mu_div8_witness, and chern_shift_square_even (ALL_ZERO_BAD)

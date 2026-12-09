# Sweep #24196 — Alexandrov-Bakelman-Pucci estimate for cone degenerate quasilinear elliptic equations (`arXiv:2612.10280`, Cycle #2630)

- **Date:** 2026-12-09
- **Paper:** *Alexandrov-Bakelman-Pucci estimate for cone degenerate quasilinear elliptic equations*, `arXiv:2612.10280` (`Analysis of PDEs, Cone Degenerate Elliptic Equations (math.AP)`)
- **Contribution:** [#21865 — `contributions/2026-12-09_cone_degenerate_abp_estimate/NOTE.md`](../contributions/2026-12-09_cone_degenerate_abp_estimate/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24101` | **Verifier SHA-256:** `43952523d1aa9eea58508d1f5f79397c3880665b4b7f41ff771ffe3e132d32a9`
- **Verification:** **CLEAN PASS** — `python -W error verify_cone_degenerate_abp_estimate.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ConeDegenerateAbpEstimate.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q ABP envelope duality, cone prefactor exponent invariance, and scaling homogeneity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including u_pos_minus_u_neg, cone_weight_cancel, and abp_scale_homogeneous (ALL_ZERO_BAD)

# Sweep #23645 — Machine learning zero clustering across the fractional quantum Hall transition (`arXiv:2612.10595`, Cycle #2524)

- **Date:** 2026-12-09
- **Paper:** *Machine learning zero clustering across the fractional quantum Hall transition*, `arXiv:2612.10595` (`Fractional Quantum Hall Transition, Zero Clustering & Regularized Risk (cond-mat.str-el)`)
- **Contribution:** [#21414 — `contributions/2026-12-09_fqh_zero_clustering_cross_entropy/NOTE.md`](../contributions/2026-12-09_fqh_zero_clustering_cross_entropy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23550` | **Verifier SHA-256:** `be8cf97664a71f23fcb392112d92bc4383a935dba92075a30f4ff192e2aa3e1e`
- **Verification:** **CLEAN PASS** — `python -W error verify_fqh_zero_clustering_cross_entropy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FqhZeroClusteringCrossEntropy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Haldane interpolating bounds, stereographic projective involution zeta*zeta_inv = 1, and L2-CE loss monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including haldane_diff_linear, haldane_monotone_eta, and reg_loss_ge_ce (ALL_ZERO_BAD)

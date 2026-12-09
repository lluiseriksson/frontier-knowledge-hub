# Machine learning zero clustering across the fractional quantum Hall transition (`arXiv:2612.10595`)

- **Cycle:** `#2524` | **Contrib:** `#21414` | **Sweep:** `#23645`
- **Opportunity ID:** `OPP-2026-12-09-23550`
- **Domain:** `Fractional Quantum Hall Transition, Zero Clustering & Regularized Risk (cond-mat.str-el)`
- **Python Verifier (`-W error`):** [`verify_fqh_zero_clustering_cross_entropy.py`](./verify_fqh_zero_clustering_cross_entropy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=be8cf97664a71f23fcb392112d92bc4383a935dba92075a30f4ff192e2aa3e1e`
- **Lean 4.36.0 Module:** [`lean/FqhZeroClusteringCrossEntropy.lean`](./lean/FqhZeroClusteringCrossEntropy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies convex Haldane pseudopotential Hamiltonian H(eta) = (1-eta)V1 + eta V3, stereographic ratio involution, and L2-CE loss monotonicity.

- Verified 3 exact-Q Haldane interpolating bounds, stereographic projective involution zeta*zeta_inv = 1, and L2-CE loss monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including haldane_diff_linear, haldane_monotone_eta, and reg_loss_ge_ce (ALL_ZERO_BAD)

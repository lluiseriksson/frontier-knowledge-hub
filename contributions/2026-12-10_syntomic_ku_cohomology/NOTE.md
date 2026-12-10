# The mod (p, v_1) syntomic cohomology of ku (`arXiv:2612.08918`)

- **Cycle:** `#3150` | **Contrib:** `#25040` | **Sweep:** `#27831`
- **Opportunity ID:** `OPP-2026-12-10-27736`
- **Domain:** `Algebraic Topology / K-Theory (math.AT; math.KT)`
- **Python Verifier (`-W error`):** [`verify_syntomic_ku_cohomology.py`](./verify_syntomic_ku_cohomology.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b23abe2ccf924700017a318ed56ed9da9d011cca4c040cbdb83e13a13490304f`
- **Lean 4.36.0 Module:** [`SyntomicKuCohomology.lean`](./SyntomicKuCohomology.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies THH_*(ku, F_p) Hilbert-Poincare series and alternating exterior Euler cancellation, motivic bidegree stem shifts for t^{p^2-p} b_1^{p-2}, and Witt difference relation mod p.

- Verified 3 exact polynomial/modular suites confirming F_p[mu_1] (x) Lambda(lambda_1, du) Poincare series for p in {3,5,7}, motivic filtration stems, and Z/pZ Witt cancellations
- Formalized 20 Init-only Lean 4.36.0 theorems including t_p2_minus_p_b1_stem, bockstein_lambda_to_mu, and u_pow_du_stem (ALL_ZERO_BAD)

# Can Language Models Learn from Failures Alone at Test Time? (`arXiv:2612.15433`)

- **Cycle:** `#3410` | **Contrib:** `#26780` | **Sweep:** `#29871`
- **Opportunity ID:** `OPP-2026-12-10-29776`
- **Domain:** `Machine Learning (cs.LG); Computation and Language (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_cored_failure_only_ttt.py`](./verify_cored_failure_only_ttt.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6700b8d1af0b7ba6735542f4265a9a8dd396464e5f228cb039d47d244ec2ada3`
- **Lean 4.36.0 Module:** [`CoredFailureOnlyTtt.lean`](./CoredFailureOnlyTtt.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact CoRed smooth-odds gradient identity c_{1/2}(p_y) = (p_y^{1/2} + p_y)/2 & unlikelihood relative boost (1 + p_y^{-1/2})/2 > 1 (eq:smo, eq:smo-grad), failure-only redistribution hit boost across 4,096 attempts, and chi-square KL anchor bound (eq:base-kl).

- Verified 3 exact-Q test-time-training suites confirming CoRed gamma=1/2 smooth-odds gradient identity, rare-branch hit probability boost, and Pearson chi2 divergence conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including smo_half_grad_identity, smo_boost_above_one, and pass_k_failure_monotone (ALL_ZERO_BAD)

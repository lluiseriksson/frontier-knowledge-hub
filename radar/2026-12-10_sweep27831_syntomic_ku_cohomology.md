# Sweep #27831 — The mod (p, v_1) syntomic cohomology of ku (`arXiv:2612.08918`, Cycle #3150)

- **Date:** 2026-12-10
- **Paper:** *The mod (p, v_1) syntomic cohomology of ku*, `arXiv:2612.08918` (`Algebraic Topology / K-Theory (math.AT; math.KT)`)
- **Contribution:** [#25040 — `contributions/2026-12-10_syntomic_ku_cohomology/NOTE.md`](../contributions/2026-12-10_syntomic_ku_cohomology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27736` | **Verifier SHA-256:** `b23abe2ccf924700017a318ed56ed9da9d011cca4c040cbdb83e13a13490304f`
- **Verification:** **CLEAN PASS** — `python -W error verify_syntomic_ku_cohomology.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SyntomicKuCohomology.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact polynomial/modular suites confirming F_p[mu_1] (x) Lambda(lambda_1, du) Poincare series for p in {3,5,7}, motivic filtration stems, and Z/pZ Witt cancellations
- Formalized 20 Init-only Lean 4.36.0 theorems including t_p2_minus_p_b1_stem, bockstein_lambda_to_mu, and u_pow_du_stem (ALL_ZERO_BAD)

# Necessary and sufficient graphical conditions for front-door identification of interventional distributions (`arXiv:2612.17270`)

- **Cycle:** `#3510` | **Contrib:** `#27265` | **Sweep:** `#30416`
- **Opportunity ID:** `OPP-2026-12-11-30321`
- **Domain:** `Statistics Theory (math.ST); Methodology (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_front_door_identification_criterion.py`](./verify_front_door_identification_criterion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dcd0f204f3c2c11023ad82511b53404a64f83d303173df5315a6c74980f7eb44`
- **Lean 4.36.0 Module:** [`FrontDoorIdentificationCriterion.lean`](./FrontDoorIdentificationCriterion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies linear-Gaussian front-door vs Frisch-Waugh-Lovell identity B*C = tau iff A = 0 (lem:gauss, lem:sink), interventional covariance decomposition A*Sigma_TT*A + B*Var(zeta)*B + Var(eta) (eq:fdgauss), and polynomial reduction search bound <= 2*|Z| + 2 (prop:reduction-poly).

- Verified 3 exact-Q causal-inference suites confirming FWL front-door agreement A=0, variance excess decomposition, and 2*|Z|+2 search complexity
- Formalized 20 Init-only Lean 4.36.0 theorems including tower_property_front_door_coeff, gaussian_cov_excess_nonneg, and reduction_search_bound_factor (ALL_ZERO_BAD)

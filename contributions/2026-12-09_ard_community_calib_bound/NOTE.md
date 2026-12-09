# Information-Theoretic Lower Bounds for Community Detection from Aggregated Relational Data (`arXiv:2612.10942`)

- **Cycle:** `#2350` | **Contrib:** `#20086` | **Sweep:** `#22137`
- **Opportunity ID:** `OPP-2026-12-09-22167`
- **Domain:** `Aggregated Relational Data Community Detection (stat.ME, math.ST)`
- **Python Verifier (`-W error`):** [`verify_ard_community_calib_bound.py`](./verify_ard_community_calib_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f82ca0ab66667f1989000a5088b0d8a001f220a9df6f1976f8ca9f49e0507421`
- **Lean 4.36.0 Module:** [`lean/ArdCommunityCalibBound.lean`](./lean/ArdCommunityCalibBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ARD graph calibration mean mu_ji = b*s_i*q, proxy perturbation slack (d*eps)^2 - (nu - b*w)^2 >= 0, and sub-Gaussian denominator cvDenom = 16*(1+U_V) >= 16.

- Verified 3 exact-Q ARD proxy calibration, c_V = 1/(16*(1+U_V)), and moment tail ratio checks
- Formalized 20 Init-only Lean 4.36.0 theorems including proxySlackSq_nonneg, cvDenom_ge_sixteen, and tailQuad_ge_xSq (ALL_ZERO_BAD)

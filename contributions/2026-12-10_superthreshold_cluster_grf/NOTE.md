# The asymptotic distribution of the size of a superthreshold cluster in a non-stationary Gaussian random field (`arXiv:2612.08914`)

- **Cycle:** `#3153` | **Contrib:** `#25043` | **Sweep:** `#27834`
- **Opportunity ID:** `OPP-2026-12-10-27739`
- **Domain:** `Probability / Statistics Theory (math.PR; math.ST)`
- **Python Verifier (`-W error`):** [`verify_superthreshold_cluster_grf.py`](./verify_superthreshold_cluster_grf.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e4a495d4b317e65e0ea16cf5d731efc105222984b76065ff20754537e107fa66`
- **Lean 4.36.0 Module:** [`SuperthresholdClusterGrf.lean`](./SuperthresholdClusterGrf.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies horizontal-window conditional complement & subadditivity lem:compchar, negative-definite local-max excursion ellipsoid volume scaling eq:lm/prop:Chenggen, and rational Mills ratio bracketing.

- Verified 3 exact-Q Gaussian excursion suites confirming HW conditional complement rules, local-maximum Hessian semi-axis product (2*E/u)^2/det(-H), and strict rational Mills ratio bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including mills_ratio_lower_gap, mills_ratio_upper_gap, and hw_inclusion_exclusion (ALL_ZERO_BAD)

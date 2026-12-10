# Sweep #27834 — The asymptotic distribution of the size of a superthreshold cluster in a non-stationary Gaussian random field (`arXiv:2612.08914`, Cycle #3153)

- **Date:** 2026-12-10
- **Paper:** *The asymptotic distribution of the size of a superthreshold cluster in a non-stationary Gaussian random field*, `arXiv:2612.08914` (`Probability / Statistics Theory (math.PR; math.ST)`)
- **Contribution:** [#25043 — `contributions/2026-12-10_superthreshold_cluster_grf/NOTE.md`](../contributions/2026-12-10_superthreshold_cluster_grf/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27739` | **Verifier SHA-256:** `e4a495d4b317e65e0ea16cf5d731efc105222984b76065ff20754537e107fa66`
- **Verification:** **CLEAN PASS** — `python -W error verify_superthreshold_cluster_grf.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SuperthresholdClusterGrf.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Gaussian excursion suites confirming HW conditional complement rules, local-maximum Hessian semi-axis product (2*E/u)^2/det(-H), and strict rational Mills ratio bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including mills_ratio_lower_gap, mills_ratio_upper_gap, and hw_inclusion_exclusion (ALL_ZERO_BAD)

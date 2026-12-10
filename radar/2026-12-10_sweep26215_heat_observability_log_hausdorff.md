# Sweep #26215 — Observability inequalities for heat equations with critical log-type Hausdorff content (`arXiv:2612.09649`, Cycle #2869)

- **Date:** 2026-12-10
- **Paper:** *Observability inequalities for heat equations with critical log-type Hausdorff content*, `arXiv:2612.09649` (`Analysis of PDEs, Log-Hausdorff Heat Observability (math.AP)`)
- **Contribution:** [#23634 — `contributions/2026-12-10_heat_observability_log_hausdorff/NOTE.md`](../contributions/2026-12-10_heat_observability_log_hausdorff/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26120` | **Verifier SHA-256:** `90d4a4e9c8a5365330c9aedb52addc90d720cdcaa1b5a7e22739b3662552c872`
- **Verification:** **CLEAN PASS** — `python -W error verify_heat_observability_hausdorff.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HeatObservabilityLogHausdorff.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering critical 1/(2*beta-1) growth, log-Hausdorff gauge monotonicity, analytic ellipticity sandwich, and partial sums < 4
- Formalized 20 Init-only Lean 4.36.0 theorems including critical_time_exponent_gt_one, gauge_log_denom_increases, and leb_robbiano_geom_partial_sum_lt_four (ALL_ZERO_BAD)

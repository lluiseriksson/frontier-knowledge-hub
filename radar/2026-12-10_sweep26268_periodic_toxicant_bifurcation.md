# Sweep #26268 — Global bifurcation of periodic solutions and propagation dynamics in a time-periodic reaction-diffusion population-toxicant system (`arXiv:2612.09526`, Cycle #2922)

- **Date:** 2026-12-10
- **Paper:** *Global bifurcation of periodic solutions and propagation dynamics in a time-periodic reaction-diffusion population-toxicant system*, `arXiv:2612.09526` (`Analysis of PDEs & Dynamical Systems (math.AP)`)
- **Contribution:** [#23687 — `contributions/2026-12-10_periodic_toxicant_bifurcation/NOTE.md`](../contributions/2026-12-10_periodic_toxicant_bifurcation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26173` | **Verifier SHA-256:** `b3ccb4fe46e439ad985e72d6ae4719c8cb28e375ad826fde776cfaf53e4721e1`
- **Verification:** **CLEAN PASS** — `python -W error verify_periodic_toxicant.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PeriodicToxicantBifurcation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q dynamical suites covering coexistence branches, 4-step periodic affine fixed point theta_0, and Jacobian trace/det stability transitions across lambda_0
- Formalized 20 Init-only Lean 4.36.0 theorems including unstable_det_neg, stable_det_pos, stable_trace_neg, and quadratic_discriminant_gt_B2 (ALL_ZERO_BAD)

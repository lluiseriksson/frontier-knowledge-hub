# Sweep #19319 — Optimal Last-Iterate Rates for Proximal Point Methods with Constant Stepsizes (`arXiv:2612.11644`, Cycle #1757)

- **Date:** 2026-12-08
- **Paper:** *Optimal Last-Iterate Rates for Proximal Point Methods with Constant Stepsizes*, `arXiv:2612.11644` (`Convex Optimization & Stochastic Approximation (math.OC, stat.ML)`)
- **Contribution:** [#17928 — `contributions/2026-12-08_last_iterate_proximal_constant_stepsize/NOTE.md`](../contributions/2026-12-08_last_iterate_proximal_constant_stepsize/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19349` | **Verifier SHA-256:** `d33b900fe720e66f1e617986279e677eb5bd0de3f95b53b01fa53179d5f71899`
- **Verification:** **CLEAN PASS** — `python -W error verify_last_iterate_proximal_constant_stepsize.py` -> `CHECKS=462`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LastIterateProximalConstantStepsize.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact rational population proximal inequality (1/(2*floor(k/2)) + 2/k)/(k - floor(k/2)) <= 9/k^2 across all k = 2..60
- Checked dyadic interval contraction 3*sqrt(K*K')/(K-K') <= 1/2 across 128 <= K/K' <= 512 and explicit 10k -> 5 backward schedule + quadratic trajectory slope
- Formalized 20 Init-only Lean 4.36.0 theorems covering dyadic contraction thresholds q >= 38, orbit_est gaps, 3r triangle bound, and Azuma exit positivity (ALL_ZERO_BAD)

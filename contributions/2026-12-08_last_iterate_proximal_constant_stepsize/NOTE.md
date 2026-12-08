# Optimal Last-Iterate Rates for Proximal Point Methods with Constant Stepsizes (`arXiv:2612.11644`)

- **Cycle:** `#1757` | **Contrib:** `#17928` | **Sweep:** `#19319`
- **Opportunity ID:** `OPP-2026-12-08-19349`
- **Domain:** `Convex Optimization & Stochastic Approximation (math.OC, stat.ML)`
- **Python Verifier (`-W error`):** [`verify_last_iterate_proximal_constant_stepsize.py`](./verify_last_iterate_proximal_constant_stepsize.py) — `CHECKS=462`, `OVERALL: ALL PASS`, `CERT_SHA256=d33b900fe720e66f1e617986279e677eb5bd0de3f95b53b01fa53179d5f71899`
- **Lean 4.36.0 Module:** [`lean/LastIterateProximalConstantStepsize.lean`](./lean/LastIterateProximalConstantStepsize.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes optimal last-iterate rates for constant-stepsize stochastic proximal point methods via 3r/k slope estimates and dyadic suffix lag contraction.

- Verified exact rational population proximal inequality (1/(2*floor(k/2)) + 2/k)/(k - floor(k/2)) <= 9/k^2 across all k = 2..60
- Checked dyadic interval contraction 3*sqrt(K*K')/(K-K') <= 1/2 across 128 <= K/K' <= 512 and explicit 10k -> 5 backward schedule + quadratic trajectory slope
- Formalized 20 Init-only Lean 4.36.0 theorems covering dyadic contraction thresholds q >= 38, orbit_est gaps, 3r triangle bound, and Azuma exit positivity (ALL_ZERO_BAD)

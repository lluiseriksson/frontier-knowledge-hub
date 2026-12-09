# Parareal with Incomplete Block Waveform Relaxation for Stochastic L2-Boosting (`arXiv:2612.10072`)

- **Cycle:** `#2708` | **Contrib:** `#22313` | **Sweep:** `#24719`
- **Opportunity ID:** `OPP-2026-12-09-24624`
- **Domain:** `Computational Statistics, Parareal Waveform Relaxation & L2-Boosting (stat.CO)`
- **Python Verifier (`-W error`):** [`verify_parareal_boosting.py`](./verify_parareal_boosting.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f3a3787aceab26da501ddf7f6551abf6a7abd13c1f437bc1d2a8999243948567`
- **Lean 4.36.0 Module:** [`lean/PararealBlockWaveformBoosting.lean`](./lean/PararealBlockWaveformBoosting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies nilpotent finite-sweep exactness Q >= L+1, Parareal fixed-point recovery, and Hessian block splitting (B+Lambda)-(Lambda-O) = B+O.

- Verified 3 exact-Q suites covering nilpotent waveform prefixes (L=2..5), exact 4-interval Parareal convergence, and Hessian splitting + bridge endpoints
- Formalized 20 Init-only Lean 4.36.0 theorems including parareal_fixed_point_identity, nilpotent_prefix_covered, and hessian_split_exact_identity (ALL_ZERO_BAD)

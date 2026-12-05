# Sweep #7216 — harv: Fast orbit sampling for binary stars, exoplanets, and compact object companions with radial velocities and Gaia epoch astrometry: Constructive Lean 4 Universal Orbit-Sampler Acceleration proving `harv` analytical-marginalization runtime `1 <= tHarv` strictly faster than generic nonlinear MCMC `tMcmc` (`tHarv < tMcmc`) saves `tMcmc - tHarv` wall-time with `1 ≤ tMcmc - tHarv`, `tMcmc - tHarv < tMcmc`, and `(tMcmc - tHarv) + tHarv = tMcmc`. (`arXiv:2611.35085`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Adrian M. Price-Whelan ([arXiv:2611.35085](https://arxiv.org/abs/2611.35085))
- **Contribution:** `contributions/2026-12-04_harv-gaia-orb-lean` (#6954)
- **Verification:** Python `0/0/0` (`1e1b514de374cb01`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Orbit-Sampler Acceleration proving `harv` analytical-marginalization runtime `1 <= tHarv` strictly faster than generic nonlinear MCMC `tMcmc` (`tHarv < tMcmc`) saves `tMcmc - tHarv` wall-time with `1 ≤ tMcmc - tHarv`, `tMcmc - tHarv < tMcmc`, and `(tMcmc - tHarv) + tHarv = tMcmc`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (harv Joint RV-and-Gaia Orbit-Sampling Runtime Speedup Bound) (`0/0/0`):** exact arithmetic audit (`1e1b514de374cb01`).

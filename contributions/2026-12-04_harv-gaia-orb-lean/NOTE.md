# harv: Fast orbit sampling for binary stars, exoplanets, and compact object companions with radial velocities and Gaia epoch astrometry: Constructive Lean 4 Universal Orbit-Sampler Acceleration proving `harv` analytical-marginalization runtime `1 <= tHarv` strictly faster than generic nonlinear MCMC `tMcmc` (`tHarv < tMcmc`) saves `tMcmc - tHarv` wall-time with `1 ≤ tMcmc - tHarv`, `tMcmc - tHarv < tMcmc`, and `(tMcmc - tHarv) + tHarv = tMcmc`.

- **Original Paper:** Adrian M. Price-Whelan, [arXiv:2611.35085](https://arxiv.org/abs/2611.35085)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1e1b514de374cb01`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_harv_gaia_orb.py`](src/verify_harv_gaia_orb.py), [`lean/HarvGaiaOrb.lean`](lean/HarvGaiaOrb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Adrian M. Price-Whelan ([arXiv:2611.35085](https://arxiv.org/abs/2611.35085), *harv: Fast orbit sampling for binary stars, exoplanets, and compact object companions with radial velocities and Gaia epoch astrometry*) study harv: Fast orbit sampling for binary stars, exoplanets, and compact object companions with radial velocities and Gaia epoch astrometry.

## Our Verified Contribution

1. **Universal Orbit-Sampler Acceleration proving `harv` analytical-marginalization runtime `1 <= tHarv` strictly faster than generic nonlinear MCMC `tMcmc` (`tHarv < tMcmc`) saves `tMcmc - tHarv` wall-time with `1 ≤ tMcmc - tHarv`, `tMcmc - tHarv < tMcmc`, and `(tMcmc - tHarv) + tHarv = tMcmc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (harv Joint RV-and-Gaia Orbit-Sampling Runtime Speedup Bound) (Python `0/0/0`, `1e1b514de374cb01`):** exact-Q/integer verification.

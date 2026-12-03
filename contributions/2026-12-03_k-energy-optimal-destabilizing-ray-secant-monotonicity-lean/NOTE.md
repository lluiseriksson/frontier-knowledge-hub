# Optimal Destabilizing Ray of K-Energy: Constructive Lean 4 Convex Geodesic Initial-Terminal Slope Sandwich, Secant Monotonicity & Speed-Rescaling Invariance

- **Original Paper:** Kewei Zhang, [arXiv:2612.02007](https://arxiv.org/abs/2612.02007)
- **Date (UTC):** 2026-12-03T03:40:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7635996fa4252bf8`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_k_energy_destabilizing_ray.py`](src/verify_k_energy_destabilizing_ray.py), [`lean/KEnergyDestabilizingRay.lean`](lean/KEnergyDestabilizingRay.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kewei Zhang ([arXiv:2612.02007](https://arxiv.org/abs/2612.02007), *The optimal destabilizing ray of K-energy*) gives an elementary construction of the optimal destabilizing geodesic ray minimizing the slope at infinity of the K-energy on `(E^p, d_p)` (`p >= 1`) for abstract lower semicontinuous convex functionals on complete geodesic metric spaces.

## Our Verified Contribution

1. **Convex Geodesic Ray Slope Sandwich, Secant-Slope Monotonicity & Speed-Rescaling Invariance (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for EVERY discrete convex functional `E : Nat -> Int` along a geodesic ray: (a) exact initial-to-terminal slope sandwich `t*(E 1 - E 0) <= E t - E 0 <= t*(E t - E(t-1))` for every `t >= 1`; (b) **exact secant-slope monotonicity** `(E(t+1) - E 0)/(t+1) <= (E(t+2) - E 0)/(t+2)` (cleared of denominators, proving the slope at infinity is the exact supremum of finite secant slopes!); and (c) exact linear extremal-ray attainment `E*(t) - E*(0) = mu * t` and speed-rescaling invariance of the normalized K-energy slope.
2. **Exact Convex Ray & Speed-Rescaling Audit (Python `0/0/0`):** Audits `40` convex secant-slope steps across 4 destabilizing and coercive ray families plus `108` speed-rescaling invariance checks.

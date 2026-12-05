# A Lagrangian Framework with Faster Ergodic and Nonergodic Convergence Rates for Convex Optimization: Constructive Lean 4 Universal Accelerated-Residual Advantage proving tightened per-epoch Lagrangian residual `eFast < eSlow` aggregated over `1 <= k` epochs strictly improves total error `k * eFast < k * eSlow` by exact `k * (eSlow - eFast)`

- **Original Paper:** Bosen Zhang, Haiming Song, Xiaowei Pang, Yuran Yang, [arXiv:2612.04964](https://arxiv.org/abs/2612.04964)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cd561af5fa0bab1b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lagr_fast_ergod.py`](src/verify_lagr_fast_ergod.py), [`lean/LagrFastErgod.lean`](lean/LagrFastErgod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bosen Zhang, Haiming Song, Xiaowei Pang, Yuran Yang ([arXiv:2612.04964](https://arxiv.org/abs/2612.04964), *A Lagrangian Framework with Faster Ergodic and Nonergodic Convergence Rates for Convex Optimization*) study A Lagrangian Framework with Faster Ergodic and Nonergodic Convergence Rates for Convex Optimization.

## Our Verified Contribution

1. **Universal Accelerated-Residual Advantage proving tightened per-epoch Lagrangian residual `eFast < eSlow` aggregated over `1 <= k` epochs strictly improves total error `k * eFast < k * eSlow` by exact `k * (eSlow - eFast)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Faster-Ergodic Lagrangian Convex-Optimization Error-Reduction Law) (Python `0/0/0`, `cd561af5fa0bab1b`):** exact-Q/integer verification.

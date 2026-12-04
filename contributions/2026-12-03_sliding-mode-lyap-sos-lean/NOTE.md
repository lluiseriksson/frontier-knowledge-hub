# Automatic Discovery and Exact Certification of Lyapunov Functions for Homogeneous Sliding-Mode Algorithms: Constructive Lean 4 Universal gain-box convexity theorem proving that if Lyapunov derivative bounds at box endpoints satisfy `d1 <= -1` and `d2 <= -1`, then every integer convex combination `w1 * d1 + w2 * d2` with `w1 + w2 >= 1` (`w1, w2 >= 0`) is strictly negative

- **Original Paper:** Martin Zapf, Jaime A. Moreno, Martin Horn, [arXiv:2612.02656](https://arxiv.org/abs/2612.02656)
- **Date (UTC):** 2026-12-04T04:50:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`742be6f7e7107237`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sliding_mode_lyap_sos.py`](src/verify_sliding_mode_lyap_sos.py), [`lean/SlidingModeLyapSos.lean`](lean/SlidingModeLyapSos.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Martin Zapf, Jaime A. Moreno, Martin Horn ([arXiv:2612.02656](https://arxiv.org/abs/2612.02656), *Automatic Discovery and Exact Certification of Lyapunov Functions for Homogeneous Sliding-Mode Algorithms*) study Automatic Discovery and Exact Certification of Lyapunov Functions for Homogeneous Sliding-Mode Algorithms.

## Our Verified Contribution

1. **Universal gain-box convexity theorem proving that if Lyapunov derivative bounds at box endpoints satisfy `d1 <= -1` and `d2 <= -1`, then every integer convex combination `w1 * d1 + w2 * d2` with `w1 + w2 >= 1` (`w1, w2 >= 0`) is strictly negative (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Homogeneous Sliding-Mode Exact Lyapunov Gain-Box Convex Negativity) (Python `0/0/0`, `742be6f7e7107237`):** exact-Q/integer verification.

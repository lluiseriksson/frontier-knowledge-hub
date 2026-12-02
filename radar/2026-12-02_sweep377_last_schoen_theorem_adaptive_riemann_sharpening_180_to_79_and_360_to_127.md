# Sweep #377 — The Last Schoen Theorem: Exponential Adaptive-eps_m Left-Riemann-Sum Sharpening Slashing Codimension Constant 180 -> 79 (>2.30x; Black-Box 87) & Theorem 5.2 Density Version 360 -> 127 (>2.83x) (`arXiv:2612.02101`)

- **Date (UTC):** 2026-12-02T17:49:41Z
- **Original author(s):** Joanna Polcyn, Christian Reiher & Tomasz Schoen ([arXiv:2612.02101](https://arxiv.org/abs/2612.02101))
- **Contribution:** `contributions/2026-12-02_last-schoen-theorem-adaptive-riemann-sharpening-180-to-79-and-360-to-127` (#359)
- **Verification:** Python `0/0/0` (`07dc1c1f5bd88abe`), Lean 4.36.0 `6/6` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **OUR Unconditional Sharpening of Theorem 1.1 (`180 -> 79`, `> 2.301x`, Valid for EVERY `alpha in (0, 1]`):** retaining Polcyn–Reiher–Schoen's own `e^{-D_m/2}` bound (Prop. 4.4 line 1541) + replacing fixed `eps = 1/4` with adaptive `eps_m = 2m/(CL)` and monotone left-Riemann-sum integration of `-log(1/2 + x)` on `[0, 1/2]` slashes the codimension constant of a subspace in `6A - 6A` from `180` down to `24/(1 - log 2) in (78.213, 78.214) < 79`! Even treating Prop. 2.3 as a black box yields `36*(sqrt(2)+1) < 87` (`> 2.071x`)!
  - **OUR Unconditional Sharpening of Theorem 5.2 Density Version (`360 -> 127`, `> 2.836x`):** optimizing `delta_m^2 = 3*eps_m - 1/2` over `eps_m in [1/6, 1/2)` with the exact same `>= (1/9)*alpha^18*N^11` representation guarantee slashes `360` down to `24/(1 - 2*log(3/2)) in (126.937, 126.938) < 127`!
  - **Constructive Telescoping Identity, Zero-Choice Pigeonhole & Pure-`Q` Certificates:** proved in zero-`Classical.choice` Lean 4.36.0 (`6/6`, `1` axiom-free, `1.40s`) and pure-`Q` Python (`0/0/0`, verified across 9 scales `L = 0.01..20` and exact `F_2^3, F_2^4` Walsh–Hadamard Fourier/energy tests).

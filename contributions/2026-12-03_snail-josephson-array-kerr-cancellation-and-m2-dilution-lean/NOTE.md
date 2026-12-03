# SNAIL vs Fluxonium/Blochnium Josephson Parametric Amplifiers: Constructive Lean 4 beta_L < 1 Kerr-Free Stability Window, 3-Wave Elimination & 1/M^2 Array Dilution

- **Original Paper:** Ahmad Salmanogli, [arXiv:2612.02174](https://arxiv.org/abs/2612.02174)
- **Date (UTC):** 2026-12-03T03:40:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`58102d4333728e8e`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_snail_kerr_amplifiers.py`](src/verify_snail_kerr_amplifiers.py), [`lean/SnailKerrAmplifiers.lean`](lean/SnailKerrAmplifiers.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ahmad Salmanogli ([arXiv:2612.02174](https://arxiv.org/abs/2612.02174), *Structure-dependent squeezing and readout performance of Josephson array parametric amplifiers: Kerr-free SNAIL cells outperform fluxonium and Blochnium*) compares SNAIL, fluxonium, and Blochnium regimes of a superconducting loop parameterized by `beta_L = alpha * N`, showing Kerr cancellation requires `beta_L < 1` (SNAIL `0.45`) and `M = 20`-cell arrays dilute residual Kerr relative to short arrays (`M <= 5`).

## Our Verified Contribution

1. **Exact `beta_L < 1` Single-Well Stability, Bare Kerr Zero Window & `1/M^2` Array Dilution (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively: (a) exact sweet-spot (`phi_0 = pi`) inductive stiffness `c2 = (1 - beta_L)/N > 0 iff beta_L = alpha*N < 1` (separating SNAIL from hysteretic fluxonium/Blochnium); (b) for EVERY junction chain length `N >= 2`, the exact bare Kerr zero point `beta_L = 1/N^2` lies strictly inside the stable window `(0, 1)`; (c) exact equilibrium 3-wave mixing elimination `N^2 * c3 = (1 - N^2) * alpha * sin(phi_0)`; and (d) exact `M`-cell series array dressed Kerr identity showing `1/M^2` dilution of normalized Kerr-to-stiffness (`16x` between `M = 5` and `M = 20`).
2. **Exact Loop-Regime, SNAIL `beta_L = 0.45` & `M`-Cell Dilution Audit (Python `0/0/0`):** Audits `N = 2..11`, exact SNAIL `beta_L = 9/20`, `27` rational Pythagorean equilibrium 3-wave identities, and `6` array sizes `M in {1,2,5,10,20,40}`.

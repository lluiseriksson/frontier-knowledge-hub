# Sweep #746 — Spectral Duality Structures & Resetting-Rate-Independent Exit Probability: Constructive Lean 4 Exact L=1/L=2 Resetting Elimination, Vieta Cancellation & 48-System Rational Audit (`arXiv:2612.04119`)

- **Date (UTC):** 2026-12-03T07:03:06Z
- **Original author(s):** Juan Antonio Vega Coso ([arXiv:2612.04119](https://arxiv.org/abs/2612.04119))
- **Contribution:** `contributions/2026-12-03_spectral-duality-resetting-invariance-vieta-cancellation-lean` (#721)
- **Verification:** Python `0/0/0` (`28b01fd17930a6a7`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal `L = 1, 2` Resetting Elimination & Vieta Cancellation (Lean 4 `3/3`, `0 Classical.choice`):** proves `(p^2 + q^2)*h0 = p^2*U` independent of `r` via exact integer elimination.
  - **48-System Exact Rational Linear-Solve Resetting Audit (`0/0/0`):** verifies exact midpoint invariance `p^L/(p^L + q^L)` across `L = 1..4` and strict off-midpoint `r`-dependence.

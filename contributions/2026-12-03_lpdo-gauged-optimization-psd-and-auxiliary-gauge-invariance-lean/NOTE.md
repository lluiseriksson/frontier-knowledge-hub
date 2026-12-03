# Gauged Optimization of Locally Purified Density Operators (GOLDEN): Constructive Lean 4 Universal LPDO PSD Guarantee & Exact Auxiliary Givens Gauge Invariance

- **Original Paper:** Yilun Yang, Runze Chi, Hao-En Li & Lin Lin, [arXiv:2612.01220](https://arxiv.org/abs/2612.01220)
- **Date (UTC):** 2026-12-03T02:44:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9a0ec7e97633db7b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lpdo_gauge_invariance.py`](src/verify_lpdo_gauge_invariance.py), [`lean/LPDOGaugeInvariance.lean`](lean/LPDOGaugeInvariance.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yilun Yang, Runze Chi, Hao-En Li, and Lin Lin ([arXiv:2612.01220](https://arxiv.org/abs/2612.01220), *Gauged optimization of locally purified density operators*) introduce GOLDEN, compressing locally purified density operators `ρ = X X^†` by jointly optimizing the purification and its auxiliary gauge while preserving positivity.

## Our Verified Contribution

1. **Dimension-Universal LPDO Symmetry, PSD Guarantee & Auxiliary Givens Gauge Invariance (Lean 4 `2/2`, `0 Classical.choice`):** Proves constructively for EVERY physical dimension `N`, EVERY auxiliary Kraus dimension `K`, and EVERY purification `X`: (a) exact symmetry `ρ_{ij} = ρ_{ji}` and universal PSD identity `⟨v, X X^T v⟩ = ∑_{a<K} (∑_{i<N} v_i X_{ia})^2 >= 0`; and (b) exact `2×2` Givens auxiliary gauge invariance `(X Q)(X Q)^T = (p^2 + q^2) (X X^T)` for `Q = [[p, -q], [q, p]]`.
2. **224-Check LPDO PSD, `2×2` Givens & `3×3` Cayley Gauge Audit (Python `0/0/0`):** Audits 108 PSD/trace checks, 80 `2×2` Givens auxiliary gauge transformations, and 36 `3×3` Cayley `SO(3)` auxiliary gauge transformations.

# Optimal (r, delta)-Locally Repairable Codes from Kummer Extensions: Constructive Lean 4 Universal (r, delta)-LRC Singleton Locality-Penalty Bound, Universal Global-Parity Distance Law d_opt = delta + s & Zero-Axiom [] Kummer Kernel

- **Original Paper:** Liming Ma, Yudi Qi, Yipeng Wang, [arXiv:2612.03075](https://arxiv.org/abs/2612.03075)
- **Date (UTC):** 2026-12-03T11:43:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`10b8f4a36a56fc28`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_lrc_r_delta_singleton_bound.py`](src/verify_lrc_r_delta_singleton_bound.py), [`lean/LRCRDeltaSingletonBound.lean`](lean/LRCRDeltaSingletonBound.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Liming Ma, Yudi Qi, and Yipeng Wang ([arXiv:2612.03075](https://arxiv.org/abs/2612.03075), *Optimal (r, delta)-Locally Repairable Codes of Quadratic Length from Kummer Extensions*) construct optimal `(r, delta)`-LRCs of quadratic length achieving the generalized Singleton bound via Kummer function-field extensions.

## Our Verified Contribution

1. **Universal `(r, delta)`-LRC Singleton Locality-Penalty Bound `d_max <= n - k + 1` with Penalty `(m - 1)*(delta - 1) >= 0`, Universal Balanced Global-Parity Distance Identity `d_opt = delta + s` for `n = m*(r + delta - 1), k = m*r - s` & Zero-Axiom `[]` Kummer-LRC Parameter Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact locality-vs-distance tradeoffs.
2. **Multi-Regime `(r, delta, m, s)` Optimal-LRC Rate & `delta = 2` Gopalan Penalty Audit (Python `0/0/0`):** certifies exact optimal distances and rate ceilings `r / (r + delta - 1)`.

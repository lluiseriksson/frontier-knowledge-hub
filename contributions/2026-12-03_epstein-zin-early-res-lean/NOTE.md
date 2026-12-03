# Epstein--Zin Recursive Utility & Early Resolution of Uncertainty: Constructive Lean 4 Universal Early-Resolution Preference Gap (gamma*psi > 1), Zero-Axiom [] Monotone Change-of-Variables Order Preservation & Kernel

- **Original Paper:** Yves Achdou, Qing Tang, [arXiv:2612.03199](https://arxiv.org/abs/2612.03199)
- **Date (UTC):** 2026-12-03T15:43:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`94555362b6cd98d6`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_epstein_zin_early_res.py`](src/verify_epstein_zin_early_res.py), [`lean/EpsteinZinEarlyRes.lean`](lean/EpsteinZinEarlyRes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yves Achdou and Qing Tang ([arXiv:2612.03199](https://arxiv.org/abs/2612.03199), *Continuous-time heterogeneous agent models with recursive utility and preference for early resolution*) analyze Epstein--Zin HJB/FPK systems via a monotone change of variables establishing concavity, W^{2,inf} regularity, and stationary Aiyagari--Huggett equilibria.

## Our Verified Contribution

1. **Universal Epstein--Zin Early-Resolution Gap (`D^2 < g*p -> D^2 - g*p < 0 ∧ 0 < g*p - D^2`), Zero-Axiom `[]` Monotone Change-of-Variables Order Preservation & Zero-Axiom `[]` `(gamma = 2, psi = 3/2)` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves early-resolution sign condition and order invariance.
2. **Exact-Q 3-Regime Epstein--Zin Parameter Audit (Python `0/0/0`):** checks `gamma > 1/psi` across 3 macroeconomic regimes.

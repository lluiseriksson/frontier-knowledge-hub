# A Fair Comparison of Sliding-Mode and Immersion-and-Invariance Observers: An Update: Constructive Lean 4 Universal Observer Lyapunov-Drop Dominance proving that if initial Lyapunov energy `v0` decays to `vSmo <= vII <= v0`, then the sliding-mode drop `v0 - vSmo` dominates the immersion-and-invariance drop `v0 - vII`

- **Original Paper:** Aldo J. Munoz-Vazquez, Juan D. Sanchez-Torres, [arXiv:2612.04776](https://arxiv.org/abs/2612.04776)
- **Date (UTC):** 2026-12-04T18:59:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`db6761e3162ca4cb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_smo_ini_obs.py`](src/verify_smo_ini_obs.py), [`lean/SmoIniObs.lean`](lean/SmoIniObs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aldo J. Munoz-Vazquez, Juan D. Sanchez-Torres ([arXiv:2612.04776](https://arxiv.org/abs/2612.04776), *A Fair Comparison of Sliding-Mode and Immersion-and-Invariance Observers: An Update*) study A Fair Comparison of Sliding-Mode and Immersion-and-Invariance Observers: An Update.

## Our Verified Contribution

1. **Universal Observer Lyapunov-Drop Dominance proving that if initial Lyapunov energy `v0` decays to `vSmo <= vII <= v0`, then the sliding-mode drop `v0 - vSmo` dominates the immersion-and-invariance drop `v0 - vII` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sliding-Mode vs Immersion-and-Invariance Observer Error-Energy Comparison) (Python `0/0/0`, `db6761e3162ca4cb`):** exact-Q/integer verification.

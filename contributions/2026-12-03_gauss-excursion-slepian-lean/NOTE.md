# Distributions for the extent and mass of high excursion clusters of smooth Gaussian random fields: Constructive Lean 4 Universal High-Level Slepian Error Improvement (u^2 < u^3 for u >= 2) & Excursion-Set Monotonicity

- **Original Paper:** Dan Cheng, Zhibing He, Haoran Shi, [arXiv:2612.00704](https://arxiv.org/abs/2612.00704)
- **Date (UTC):** 2026-12-03T17:03:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2716366687d9ea18`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_gauss_excursion_slepian.py`](src/verify_gauss_excursion_slepian.py), [`lean/GaussExcursionSlepian.lean`](lean/GaussExcursionSlepian.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dan Cheng, Zhibing He, Haoran Shi ([arXiv:2612.00704](https://arxiv.org/abs/2612.00704), *Distributions for the extent and mass of high excursion clusters of smooth Gaussian random fields*) prove Kac-Rice Weibull limits for high-excursion cluster extent/mass with O(u^{-2}) error and refine them to O(u^{-3}) via Slepian conditional expansions.

## Our Verified Contribution

1. **Universal High-Level Slepian Error Improvement (u^2 < u^3 for u >= 2) & Excursion-Set Monotonicity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Factor-u Slepian Accuracy Gain Audit (Python `0/0/0`, `2716366687d9ea18`):** exact-Q/integer verification.

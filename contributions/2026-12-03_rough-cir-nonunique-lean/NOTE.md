# Pathwise Non-Uniqueness of the Rough CIR and the Rough Heston Model: Constructive Lean 4 Universal Rough-Hurst Duality alpha + H = 1/2 & Huber Positive-Parameter Non-Uniqueness Transfer

- **Original Paper:** Florian Huber, [arXiv:2612.01310](https://arxiv.org/abs/2612.01310)
- **Date (UTC):** 2026-12-03T17:02:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5643e85707dd04e6`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_rough_cir_nonunique.py`](src/verify_rough_cir_nonunique.py), [`lean/RoughCirNonunique.lean`](lean/RoughCirNonunique.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Florian Huber ([arXiv:2612.01310](https://arxiv.org/abs/2612.01310), *Pathwise Non-Uniqueness of the Rough CIR and the Rough Heston Model*) prove the rough CIR equation (alpha in (0, 1/2)) is pathwise unique iff x_0 = b = 0, so rough Heston is unique in law yet not pathwise unique.

## Our Verified Contribution

1. **Universal Rough-Hurst Duality alpha + H = 1/2 & Huber Positive-Parameter Non-Uniqueness Transfer (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Alpha-Hurst Band & Parameter-Grid Audit (Python `0/0/0`, `5643e85707dd04e6`):** exact-Q/integer verification.

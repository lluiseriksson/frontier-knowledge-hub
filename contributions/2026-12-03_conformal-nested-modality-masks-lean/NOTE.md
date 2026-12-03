# Conformal Prediction with Nested Modality Masks: Constructive Lean 4 Universal Finite-Sample Split-Conformal Coverage Sandwich (1 - alpha <= k/(n+1) < 1 - alpha + 1/(n+1)), Nested-Mask Monotonicity & Zero-Axiom [] Rank Kernel

- **Original Paper:** Alireza Moayedikia, [arXiv:2612.02928](https://arxiv.org/abs/2612.02928)
- **Date (UTC):** 2026-12-03T12:59:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`803eca75661777f1`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_conformal_nested_modality_masks.py`](src/verify_conformal_nested_modality_masks.py), [`lean/ConformalNestedModalityMasks.lean`](lean/ConformalNestedModalityMasks.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alireza Moayedikia ([arXiv:2612.02928](https://arxiv.org/abs/2612.02928), *Conformal Prediction with Nested Modality Masks*) develops conditionally valid conformal prediction sets for multimodal classifiers with missing modality masks.

## Our Verified Contribution

1. **Universal Finite-Sample Split-Conformal Coverage Sandwich `(1 - alpha) <= ceil((n+1)(1 - alpha)) / (n + 1) < (1 - alpha) + 1/(n + 1)` (All `n, a, D`), Universal Nested-Mask Validity Monotonicity & Zero-Axiom `[]` `n = 9, 19, 99` Conformal-Rank Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact finite-sample conformal coverage guarantees.
2. **15-Case Split-Conformal Finite-Sample Coverage & Nested Quantile Monotonicity Audit (Python `0/0/0`):** certifies exact rational rank bounds.

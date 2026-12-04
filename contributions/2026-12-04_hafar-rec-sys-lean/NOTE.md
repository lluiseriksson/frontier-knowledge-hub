# HAFAR: Hallucination-Aware Filtering and Augmentation Refinement for LLM-Augmented Recommender Systems: Constructive Lean 4 Universal Hallucination-Pruning Precision Gain proving filtering `1 <= kDrop <= nHall` hallucinated items while retaining `1 <= nRel` relevant items strictly lifts recommendation precision in cross-multiplied exact form `nRel * (nRel + (nHall - kDrop)) < nRel * (nRel + nHall)`

- **Original Paper:** Faisal Baber, Dmitry I. Ignatov, Majid Sohrabi, [arXiv:2612.05834](https://arxiv.org/abs/2612.05834)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`74c7e32047cba93d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hafar_rec_sys.py`](src/verify_hafar_rec_sys.py), [`lean/HafarRecSys.lean`](lean/HafarRecSys.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Faisal Baber, Dmitry I. Ignatov, Majid Sohrabi ([arXiv:2612.05834](https://arxiv.org/abs/2612.05834), *HAFAR: Hallucination-Aware Filtering and Augmentation Refinement for LLM-Augmented Recommender Systems*) study HAFAR: Hallucination-Aware Filtering and Augmentation Refinement for LLM-Augmented Recommender Systems.

## Our Verified Contribution

1. **Universal Hallucination-Pruning Precision Gain proving filtering `1 <= kDrop <= nHall` hallucinated items while retaining `1 <= nRel` relevant items strictly lifts recommendation precision in cross-multiplied exact form `nRel * (nRel + (nHall - kDrop)) < nRel * (nRel + nHall)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HAFAR Hallucination-Aware Filtering Recommender Precision Lift) (Python `0/0/0`, `74c7e32047cba93d`):** exact-Q/integer verification.

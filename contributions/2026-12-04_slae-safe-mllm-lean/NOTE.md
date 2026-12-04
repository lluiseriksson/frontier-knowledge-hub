# SLAE: Sparse Locality-Aware Editing for Safety-Aligned MLLMs: Constructive Lean 4 Universal Sparse-Edit Locality Bound proving restricting safety-alignment updates to `pEdit` localized neurons while keeping `pFroz >= 1` general-capability neurons untouched (`pEdit + pFroz = pTot`) strictly bounds modified footprint `pEdit < pTot ∧ pTot - pEdit = pFroz`

- **Original Paper:** Jiaqing Li, Shide Zhou, Tianlong Yu, Kailong Wang, [arXiv:2612.05336](https://arxiv.org/abs/2612.05336)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f8d786aa4d0b7106`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_slae_safe_mllm.py`](src/verify_slae_safe_mllm.py), [`lean/SlaeSafeMllm.lean`](lean/SlaeSafeMllm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiaqing Li, Shide Zhou, Tianlong Yu, Kailong Wang ([arXiv:2612.05336](https://arxiv.org/abs/2612.05336), *SLAE: Sparse Locality-Aware Editing for Safety-Aligned MLLMs*) study SLAE: Sparse Locality-Aware Editing for Safety-Aligned MLLMs.

## Our Verified Contribution

1. **Universal Sparse-Edit Locality Bound proving restricting safety-alignment updates to `pEdit` localized neurons while keeping `pFroz >= 1` general-capability neurons untouched (`pEdit + pFroz = pTot`) strictly bounds modified footprint `pEdit < pTot ∧ pTot - pEdit = pFroz` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SLAE Sparse Locality-Aware MLLM Safety-Editing Parameter Preservation Bound) (Python `0/0/0`, `f8d786aa4d0b7106`):** exact-Q/integer verification.

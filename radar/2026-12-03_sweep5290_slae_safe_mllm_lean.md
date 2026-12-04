# Sweep #5290 — SLAE: Sparse Locality-Aware Editing for Safety-Aligned MLLMs: Constructive Lean 4 Universal Sparse-Edit Locality Bound proving restricting safety-alignment updates to `pEdit` localized neurons while keeping `pFroz >= 1` general-capability neurons untouched (`pEdit + pFroz = pTot`) strictly bounds modified footprint `pEdit < pTot ∧ pTot - pEdit = pFroz` (`arXiv:2612.05336`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Jiaqing Li, Shide Zhou, Tianlong Yu, Kailong Wang ([arXiv:2612.05336](https://arxiv.org/abs/2612.05336))
- **Contribution:** `contributions/2026-12-04_slae-safe-mllm-lean` (#5126)
- **Verification:** Python `0/0/0` (`f8d786aa4d0b7106`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Sparse-Edit Locality Bound proving restricting safety-alignment updates to `pEdit` localized neurons while keeping `pFroz >= 1` general-capability neurons untouched (`pEdit + pFroz = pTot`) strictly bounds modified footprint `pEdit < pTot ∧ pTot - pEdit = pFroz` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SLAE Sparse Locality-Aware MLLM Safety-Editing Parameter Preservation Bound) (`0/0/0`):** exact arithmetic audit (`f8d786aa4d0b7106`).

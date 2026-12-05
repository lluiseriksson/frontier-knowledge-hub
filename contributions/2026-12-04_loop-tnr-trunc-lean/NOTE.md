# Controlling truncation errors in loop tensor network renormalization: Constructive Lean 4 Universal Loop-TNR SVD Split proving total squared singular-value spectrum weight `wTot` partitioned into bond-dimension-retained weight `wKeep` and controlled truncated tail `1 <= wTr` (`wKeep + wTr = wTot`) satisfies `wKeep < wTot` and `wTot - wKeep = wTr`.

- **Original Paper:** Rikuto Fushio, Kokin Cho, Yuta Yamamoto et al., [arXiv:2611.33807](https://arxiv.org/abs/2611.33807)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c61fa3abf0026619`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_loop_tnr_trunc.py`](src/verify_loop_tnr_trunc.py), [`lean/LoopTnrTrunc.lean`](lean/LoopTnrTrunc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rikuto Fushio, Kokin Cho, Yuta Yamamoto et al. ([arXiv:2611.33807](https://arxiv.org/abs/2611.33807), *Controlling truncation errors in loop tensor network renormalization*) study Controlling truncation errors in loop tensor network renormalization.

## Our Verified Contribution

1. **Universal Loop-TNR SVD Split proving total squared singular-value spectrum weight `wTot` partitioned into bond-dimension-retained weight `wKeep` and controlled truncated tail `1 <= wTr` (`wKeep + wTr = wTot`) satisfies `wKeep < wTot` and `wTot - wKeep = wTr`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Loop-TNR Singular-Value Retained-Weight vs Truncation-Error Conservation) (Python `0/0/0`, `c61fa3abf0026619`):** exact-Q/integer verification.

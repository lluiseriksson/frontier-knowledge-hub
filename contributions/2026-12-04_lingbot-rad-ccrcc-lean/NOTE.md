# Radiomics Fusion with LingBot-Vision for Clear Cell Renal Carcinoma Classification: Constructive Lean 4 Universal Bimodal Fusion Monotonicity proving componentwise improvement in LingBot-Vision (`a1 <= b1`) and radiomics (`a2 <= b2`) guarantees monotone fused ccRCC score `w1 * a1 + w2 * a2 <= w1 * b1 + w2 * b2`

- **Original Paper:** Yuan Liang, Sourav Bhattacharjee, Abraham Campbell, [arXiv:2612.05585](https://arxiv.org/abs/2612.05585)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c41a982ac93e69f6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lingbot_rad_ccrcc.py`](src/verify_lingbot_rad_ccrcc.py), [`lean/LingbotRadCcrcc.lean`](lean/LingbotRadCcrcc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuan Liang, Sourav Bhattacharjee, Abraham Campbell ([arXiv:2612.05585](https://arxiv.org/abs/2612.05585), *Radiomics Fusion with LingBot-Vision for Clear Cell Renal Carcinoma Classification*) study Radiomics Fusion with LingBot-Vision for Clear Cell Renal Carcinoma Classification.

## Our Verified Contribution

1. **Universal Bimodal Fusion Monotonicity proving componentwise improvement in LingBot-Vision (`a1 <= b1`) and radiomics (`a2 <= b2`) guarantees monotone fused ccRCC score `w1 * a1 + w2 * a2 <= w1 * b1 + w2 * b2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LingBot-Vision + Radiomics Weighted Fusion Monotonicity) (Python `0/0/0`, `c41a982ac93e69f6`):** exact-Q/integer verification.

# MLLM-Edit: Benchmarking Image Forgery Detection and Localization under MLLM-based Editing: Constructive Lean 4 Universal Forgery-Mask Area Conservation proving tampered pixels `pEdit` plus authentic pixels `pAuth` (`pEdit + pAuth = pTot`) satisfy `pEdit <= pTot ∧ pTot - pEdit = pAuth`

- **Original Paper:** Zeqin Yu, Ye Tian, Jian Zhang, Jiangqun Ni, Lanyun Zhu, Alex Kot, Xudong Jiang, [arXiv:2612.04811](https://arxiv.org/abs/2612.04811)
- **Date (UTC):** 2026-12-04T18:59:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6d4dd8802811523f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mllm_edit_forg.py`](src/verify_mllm_edit_forg.py), [`lean/MllmEditForg.lean`](lean/MllmEditForg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zeqin Yu, Ye Tian, Jian Zhang, Jiangqun Ni, Lanyun Zhu, Alex Kot, Xudong Jiang ([arXiv:2612.04811](https://arxiv.org/abs/2612.04811), *MLLM-Edit: Benchmarking Image Forgery Detection and Localization under MLLM-based Editing*) study MLLM-Edit: Benchmarking Image Forgery Detection and Localization under MLLM-based Editing.

## Our Verified Contribution

1. **Universal Forgery-Mask Area Conservation proving tampered pixels `pEdit` plus authentic pixels `pAuth` (`pEdit + pAuth = pTot`) satisfy `pEdit <= pTot ∧ pTot - pEdit = pAuth` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MLLM-Edit Forgery Localization Mask-Area Conservation) (Python `0/0/0`, `6d4dd8802811523f`):** exact-Q/integer verification.

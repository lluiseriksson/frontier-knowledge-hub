# Prediction Can Benefit Understanding: Visual Prediction as Complementary Supervision for Video LLMs: Constructive Lean 4 Universal supervision-expansion theorem proving adding `1 <= nVis` unobserved-video prediction targets onto language-only supervision (`nLang`) strictly increases total training signal (`nLang < nLang + nVis`)

- **Original Paper:** Haoyu Wang, Xiannan Li, Liuyang Bian, Zitong Zheng, Ruiyang Huang, Fan Wang, [arXiv:2612.02876](https://arxiv.org/abs/2612.02876)
- **Date (UTC):** 2026-12-04T04:51:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a515318bf3d18427`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vis_pred_vidlm.py`](src/verify_vis_pred_vidlm.py), [`lean/VisPredVidlm.lean`](lean/VisPredVidlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoyu Wang, Xiannan Li, Liuyang Bian, Zitong Zheng, Ruiyang Huang, Fan Wang ([arXiv:2612.02876](https://arxiv.org/abs/2612.02876), *Prediction Can Benefit Understanding: Visual Prediction as Complementary Supervision for Video LLMs*) study Prediction Can Benefit Understanding: Visual Prediction as Complementary Supervision for Video LLMs.

## Our Verified Contribution

1. **Universal supervision-expansion theorem proving adding `1 <= nVis` unobserved-video prediction targets onto language-only supervision (`nLang`) strictly increases total training signal (`nLang < nLang + nVis`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Video-LLM Visual-Prediction Complementary Supervision Expansion) (Python `0/0/0`, `a515318bf3d18427`):** exact-Q/integer verification.

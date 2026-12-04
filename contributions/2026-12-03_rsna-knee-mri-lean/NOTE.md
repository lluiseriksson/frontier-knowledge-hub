# LLM Report Pseudo-Labeling for Multi-Label Knee MRI Classification: Shared Errors, Bounded Student Gains, and Evaluation Pitfalls: Constructive Lean 4 Universal multi-label audit-subset conservation theorem (`ngold + npseudo = N`, `0 < npseudo`, `0 < F`)

- **Original Paper:** Sanghyeok Park, Hyekyo Jeong, Seungchan Baek, Kanghoun Lee, Eunchan Hwang, Namkug Kim, [arXiv:2612.03312](https://arxiv.org/abs/2612.03312)
- **Date (UTC):** 2026-12-04T02:33:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8aaa4b60572912fc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rsna_knee_mri.py`](src/verify_rsna_knee_mri.py), [`lean/RsnaKneeMri.lean`](lean/RsnaKneeMri.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sanghyeok Park, Hyekyo Jeong, Seungchan Baek, Kanghoun Lee, Eunchan Hwang, Namkug Kim ([arXiv:2612.03312](https://arxiv.org/abs/2612.03312), *LLM Report Pseudo-Labeling for Multi-Label Knee MRI Classification: Shared Errors, Bounded Student Gains, and Evaluation Pitfalls*) study LLM Report Pseudo-Labeling for Multi-Label Knee MRI Classification: Shared Errors, Bounded Student Gains, and Evaluation Pitfalls.

## Our Verified Contribution

1. **Universal multi-label audit-subset conservation theorem (`ngold + npseudo = N`, `0 < npseudo`, `0 < F`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RSNA 2026 Knee MRI Pseudo-Labeling (`4,407` Studies × `12` Findings): Audit-Subset Law) (Python `0/0/0`, `8aaa4b60572912fc`):** exact-Q/integer verification.

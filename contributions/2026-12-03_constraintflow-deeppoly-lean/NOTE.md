# ConstraintFlow: Specifying, Verifying, and Executing DNN Certifiers: Constructive Lean 4 Universal DeepPoly ReLU Triangle Upper-Chord Soundness & Lower-Bound Soundness

- **Original Paper:** Avaljot Singh, Yasmin Chandini Sarita, Qiuhan Gu, Dushyant Bharadwaj, Heng Zhong et al., [arXiv:2612.00064](https://arxiv.org/abs/2612.00064)
- **Date (UTC):** 2026-12-03T17:02:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d5d314419c91b4a8`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_constraintflow_deeppoly.py`](src/verify_constraintflow_deeppoly.py), [`lean/ConstraintflowDeeppoly.lean`](lean/ConstraintflowDeeppoly.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Avaljot Singh, Yasmin Chandini Sarita, Qiuhan Gu, Dushyant Bharadwaj, Heng Zhong et al. ([arXiv:2612.00064](https://arxiv.org/abs/2612.00064), *ConstraintFlow: Specifying, Verifying, and Executing DNN Certifiers*) present ConstraintFlow for specifying, verifying soundness, and compiling abstract-interpretation DNN certifiers with 7.1x GPU speedup.

## Our Verified Contribution

1. **Universal DeepPoly ReLU Triangle Upper-Chord Soundness & Lower-Bound Soundness (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Crossing-Interval DeepPoly ReLU Soundness Audit (Python `0/0/0`, `d5d314419c91b4a8`):** exact-Q/integer verification.

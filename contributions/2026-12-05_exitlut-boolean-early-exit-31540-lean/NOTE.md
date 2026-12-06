# ExitLUT: Boolean Early Exits for Efficient FPGA-Based Neural Network Inference: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Oliver Cassidy, Marta Andronic, George A. Constantinides, [arXiv:2611.31540](https://arxiv.org/abs/2611.31540)
- **Date (UTC):** 2026-12-06T03:34:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d660e7e205196c96`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_exitlut_boolean_early_exit_31540.py`](src/verify_exitlut_boolean_early_exit_31540.py), [`lean/ExitlutBooleanEarlyExit31540.lean`](lean/ExitlutBooleanEarlyExit31540.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Oliver Cassidy, Marta Andronic, George A. Constantinides ([arXiv:2611.31540](https://arxiv.org/abs/2611.31540), *ExitLUT: Boolean Early Exits for Efficient FPGA-Based Neural Network Inference*) present results in cs.AR.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `d660e7e205196c96`):** exact rational/integer verification.

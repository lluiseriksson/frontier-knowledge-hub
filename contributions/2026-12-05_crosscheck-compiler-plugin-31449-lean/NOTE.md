# CrossCheck II: A Compiler Plugin for Certified Cost Bounds of Real-Time C and C++ Code, and its Evaluation: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Luca Dall'Olio, [arXiv:2611.31449](https://arxiv.org/abs/2611.31449)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fcc413e43692a7fc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_crosscheck_compiler_plugin_31449.py`](src/verify_crosscheck_compiler_plugin_31449.py), [`lean/CrosscheckCompilerPlugin31449.lean`](lean/CrosscheckCompilerPlugin31449.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luca Dall'Olio ([arXiv:2611.31449](https://arxiv.org/abs/2611.31449), *CrossCheck II: A Compiler Plugin for Certified Cost Bounds of Real-Time C and C++ Code, and its Evaluation*) present results in cs.LO.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `fcc413e43692a7fc`):** exact rational/integer verification.

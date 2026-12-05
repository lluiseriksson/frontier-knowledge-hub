# C-to-Rust Translation Validation at the LLVM IR Level via AI-Assisted Refinement Proof: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Eunsu Kim, Sukyoung Ryu, Jaemin Hong, [arXiv:2611.18036](https://arxiv.org/abs/2611.18036)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fe3bc99fe157176e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rust_translation_validatio_18036.py`](src/verify_rust_translation_validatio_18036.py), [`lean/RustTranslationValidatio18036.lean`](lean/RustTranslationValidatio18036.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eunsu Kim, Sukyoung Ryu, Jaemin Hong ([arXiv:2611.18036](https://arxiv.org/abs/2611.18036), *C-to-Rust Translation Validation at the LLVM IR Level via AI-Assisted Refinement Proof*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `fe3bc99fe157176e`):** exact rational/integer verification.

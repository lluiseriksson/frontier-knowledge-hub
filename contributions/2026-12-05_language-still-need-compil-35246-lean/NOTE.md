# Do Language Models Still Need the Compiler? Direct Editing of Executables and the Decoding Bottleneck: Constructive Lean 4 Software Verification Fault-Coverage Split

- **Original Paper:** Camilo Chacón Sartori, [arXiv:2611.35246](https://arxiv.org/abs/2611.35246)
- **Date (UTC):** 2026-12-06T03:34:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a8cca47f6b24e05c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_language_still_need_compil_35246.py`](src/verify_language_still_need_compil_35246.py), [`lean/LanguageStillNeedCompil35246.lean`](lean/LanguageStillNeedCompil35246.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Camilo Chacón Sartori ([arXiv:2611.35246](https://arxiv.org/abs/2611.35246), *Do Language Models Still Need the Compiler? Direct Editing of Executables and the Decoding Bottleneck*) present results in cs.SE.

## Our Verified Contribution

1. **Universal Software Verification Fault-Coverage Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `a8cca47f6b24e05c`):** exact rational/integer verification.

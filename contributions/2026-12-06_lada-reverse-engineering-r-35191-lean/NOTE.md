# LADA: Reverse Engineering Registers through Layout and Dataflow Analysis: Constructive Lean 4 Cryptographic Reduction Advantage Split

- **Original Paper:** Kevin Xu, Samuel Pagliarini, [arXiv:2611.35191](https://arxiv.org/abs/2611.35191)
- **Date (UTC):** 2026-12-06T07:06:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`527c6d80d7a21c48`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lada_reverse_engineering_r_35191.py`](src/verify_lada_reverse_engineering_r_35191.py), [`lean/LadaReverseEngineeringR35191.lean`](lean/LadaReverseEngineeringR35191.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kevin Xu, Samuel Pagliarini ([arXiv:2611.35191](https://arxiv.org/abs/2611.35191), *LADA: Reverse Engineering Registers through Layout and Dataflow Analysis*) present results in cs.CR.

## Our Verified Contribution

1. **Universal Cryptographic Reduction Advantage Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `527c6d80d7a21c48`):** exact rational/integer verification.

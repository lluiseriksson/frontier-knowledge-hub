# SAFE: Formal Specification and Implementation of a Scalable Analysis Framework for ECMAScript: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Hongki Lee, Sooncheol Won, Joonho Jin et al., [arXiv:2611.21148](https://arxiv.org/abs/2611.21148)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8c85dd414e41bded`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_safe_formal_specification_21148.py`](src/verify_safe_formal_specification_21148.py), [`lean/SafeFormalSpecification21148.lean`](lean/SafeFormalSpecification21148.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hongki Lee, Sooncheol Won, Joonho Jin et al. ([arXiv:2611.21148](https://arxiv.org/abs/2611.21148), *SAFE: Formal Specification and Implementation of a Scalable Analysis Framework for ECMAScript*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `8c85dd414e41bded`):** exact rational/integer verification.

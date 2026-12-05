# Handling JAX: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Oghenevwogaga Ebresafe, Daniel Zheng, Gordon Plotkin et al., [arXiv:2611.03918](https://arxiv.org/abs/2611.03918)
- **Date (UTC):** 2026-12-05T21:49:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4ea3695171ff2582`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_handling_jax_03918.py`](src/verify_handling_jax_03918.py), [`lean/HandlingJax03918.lean`](lean/HandlingJax03918.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Oghenevwogaga Ebresafe, Daniel Zheng, Gordon Plotkin et al. ([arXiv:2611.03918](https://arxiv.org/abs/2611.03918), *Handling JAX*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `4ea3695171ff2582`):** exact rational/integer verification.

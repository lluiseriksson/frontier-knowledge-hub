# Lecture Notes on OpenAI paper "Scale and conformal symmetry in four-dimensional operational quantum field theory": Constructive Lean 4 Universal Conformal-Algebra Generator Split proving full conformal group generators `nConf` partitioned into Poincare-plus-dilation generators `nSc` and special-conformal transformations `1 <= nSct` (`nSc + nSct = nConf`) satisfies `nSc < nConf` and `nConf - nSc = nSct`.

- **Original Paper:** Yu Nakayama, [arXiv:2611.39283](https://arxiv.org/abs/2611.39283)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`958abf9d12ce533d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_scale_conf_oqft.py`](src/verify_scale_conf_oqft.py), [`lean/ScaleConfOqft.lean`](lean/ScaleConfOqft.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yu Nakayama ([arXiv:2611.39283](https://arxiv.org/abs/2611.39283), *Lecture Notes on OpenAI paper "Scale and conformal symmetry in four-dimensional operational quantum field theory"*) study Lecture Notes on OpenAI paper "Scale and conformal symmetry in four-dimensional operational quantum field theory".

## Our Verified Contribution

1. **Universal Conformal-Algebra Generator Split proving full conformal group generators `nConf` partitioned into Poincare-plus-dilation generators `nSc` and special-conformal transformations `1 <= nSct` (`nSc + nSct = nConf`) satisfies `nSc < nConf` and `nConf - nSc = nSct`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (4D Conformal Group SO(4,2) Poincare-Plus-Dilation vs Special-Conformal Generator Count) (Python `0/0/0`, `958abf9d12ce533d`):** exact-Q/integer verification.

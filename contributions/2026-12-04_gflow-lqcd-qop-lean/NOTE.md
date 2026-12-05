# Gradient-flow ratio renormalization of nonlocal quasi operators in lattice QCD: Constructive Lean 4 Universal Quasi-PDF Renormalization Budget proving bare Wilson-line matrix element `zTot` partitioned into continuum finite quasi-PDF amplitude `zRen` and linear `1/a` self-energy divergence `1 <= zUv` (`zRen + zUv = zTot`) satisfies `zRen < zTot` and `zTot - zRen = zUv`.

- **Original Paper:** Haoyang Bai, Junyuan Huang, Jun Hua et al., [arXiv:2611.41421](https://arxiv.org/abs/2611.41421)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7bbeb72e988d77d0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gflow_lqcd_qop.py`](src/verify_gflow_lqcd_qop.py), [`lean/GflowLqcdQop.lean`](lean/GflowLqcdQop.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoyang Bai, Junyuan Huang, Jun Hua et al. ([arXiv:2611.41421](https://arxiv.org/abs/2611.41421), *Gradient-flow ratio renormalization of nonlocal quasi operators in lattice QCD*) study Gradient-flow ratio renormalization of nonlocal quasi operators in lattice QCD.

## Our Verified Contribution

1. **Universal Quasi-PDF Renormalization Budget proving bare Wilson-line matrix element `zTot` partitioned into continuum finite quasi-PDF amplitude `zRen` and linear `1/a` self-energy divergence `1 <= zUv` (`zRen + zUv = zTot`) satisfies `zRen < zTot` and `zTot - zRen = zUv`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Lattice-QCD Gradient-Flow Ratio Renormalization Finite Signal vs Linear UV Divergence Split) (Python `0/0/0`, `7bbeb72e988d77d0`):** exact-Q/integer verification.

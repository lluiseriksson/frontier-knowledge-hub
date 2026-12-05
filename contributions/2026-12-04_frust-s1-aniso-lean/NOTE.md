# Nontrivial criticality and weakly first-order transitions in the frustrated spin-1 chain with single-ion anisotropy: Constructive Lean 4 Universal Spin-1 Local-Weight Conservation proving total spin-1 local probability `wTot` split between single-ion-favored `Sz=0` weight `w0` and magnetic `Sz=+-1` weight `1 <= wPm` (`w0 + wPm = wTot`) satisfies `w0 < wTot` and `wTot - w0 = wPm`.

- **Original Paper:** Qiang Luo, Shijie Hu, Jize Zhao et al., [arXiv:2611.34145](https://arxiv.org/abs/2611.34145)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1cc7c0e9e4b33ef2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_frust_s1_aniso.py`](src/verify_frust_s1_aniso.py), [`lean/FrustS1Aniso.lean`](lean/FrustS1Aniso.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qiang Luo, Shijie Hu, Jize Zhao et al. ([arXiv:2611.34145](https://arxiv.org/abs/2611.34145), *Nontrivial criticality and weakly first-order transitions in the frustrated spin-1 chain with single-ion anisotropy*) study Nontrivial criticality and weakly first-order transitions in the frustrated spin-1 chain with single-ion anisotropy.

## Our Verified Contribution

1. **Universal Spin-1 Local-Weight Conservation proving total spin-1 local probability `wTot` split between single-ion-favored `Sz=0` weight `w0` and magnetic `Sz=+-1` weight `1 <= wPm` (`w0 + wPm = wTot`) satisfies `w0 < wTot` and `wTot - w0 = wPm`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Frustrated Spin-1 Chain Large-D Anisotropy Sz=0 vs Sz=+-1 State-Weight Split) (Python `0/0/0`, `1cc7c0e9e4b33ef2`):** exact-Q/integer verification.

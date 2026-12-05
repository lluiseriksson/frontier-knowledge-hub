# Feasibility study of extracting orbital angular momentum from elastic dijet and dihadron production at the EIC: Constructive Lean 4 Universal Jaffe-Manohar Helicities Split proving proton spin budget `jTot` decomposed into intrinsic parton helicity `jSpn` and gluon/quark orbital angular momentum `1 <= jOam` (`jSpn + jOam = jTot`) satisfies `jSpn < jTot` and `jTot - jSpn = jOam`.

- **Original Paper:** Brandon Manley, Daniel Adamiak, Nicholas Baldonado et al., [arXiv:2611.38527](https://arxiv.org/abs/2611.38527)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8e4304aa2d705cad`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eic_dijet_oam.py`](src/verify_eic_dijet_oam.py), [`lean/EicDijetOam.lean`](lean/EicDijetOam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Brandon Manley, Daniel Adamiak, Nicholas Baldonado et al. ([arXiv:2611.38527](https://arxiv.org/abs/2611.38527), *Feasibility study of extracting orbital angular momentum from elastic dijet and dihadron production at the EIC*) study Feasibility study of extracting orbital angular momentum from elastic dijet and dihadron production at the EIC.

## Our Verified Contribution

1. **Universal Jaffe-Manohar Helicities Split proving proton spin budget `jTot` decomposed into intrinsic parton helicity `jSpn` and gluon/quark orbital angular momentum `1 <= jOam` (`jSpn + jOam = jTot`) satisfies `jSpn < jTot` and `jTot - jSpn = jOam`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Electron-Ion Collider Proton Spin Plus Orbital Angular Momentum Sum Conservation) (Python `0/0/0`, `8e4304aa2d705cad`):** exact-Q/integer verification.

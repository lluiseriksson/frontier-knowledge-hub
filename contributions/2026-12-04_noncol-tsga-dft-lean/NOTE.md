# The transverse spin-gradient approximation in noncollinear spin density functional theory: Constructive Lean 4 Universal Spin-Gradient Split proving total exchange-correlation spin-gradient weight `gTot` decomposed into collinear longitudinal magnitude gradient `gLon` and noncollinear transverse directional twist `1 <= gTrv` (`gLon + gTrv = gTot`) satisfies `gLon < gTot` and `gTot - gLon = gTrv`.

- **Original Paper:** Mihály A. Csirik, [arXiv:2611.34301](https://arxiv.org/abs/2611.34301)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bb64afcb18e009a1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_noncol_tsga_dft.py`](src/verify_noncol_tsga_dft.py), [`lean/NoncolTsgaDft.lean`](lean/NoncolTsgaDft.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mihály A. Csirik ([arXiv:2611.34301](https://arxiv.org/abs/2611.34301), *The transverse spin-gradient approximation in noncollinear spin density functional theory*) study The transverse spin-gradient approximation in noncollinear spin density functional theory.

## Our Verified Contribution

1. **Universal Spin-Gradient Split proving total exchange-correlation spin-gradient weight `gTot` decomposed into collinear longitudinal magnitude gradient `gLon` and noncollinear transverse directional twist `1 <= gTrv` (`gLon + gTrv = gTot`) satisfies `gLon < gTot` and `gTot - gLon = gTrv`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Noncollinear Spin-DFT Longitudinal-vs-Transverse Spin-Gradient Energy Partition) (Python `0/0/0`, `bb64afcb18e009a1`):** exact-Q/integer verification.

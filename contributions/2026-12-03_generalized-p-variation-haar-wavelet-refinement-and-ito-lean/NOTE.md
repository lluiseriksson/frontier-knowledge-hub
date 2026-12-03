# Generalized p-th Variation & Wavelets: Constructive Lean 4 Exact Dyadic Haar-Wavelet Quadratic-Variation Refinement Identity & Partition-Independent Pathwise Ito Formula

- **Original Paper:** Purba Das & Celine Esser, [arXiv:2612.01560](https://arxiv.org/abs/2612.01560)
- **Date (UTC):** 2026-12-03T02:44:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9b07c1de91516e98`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_wavelet_variation_ito.py`](src/verify_wavelet_variation_ito.py), [`lean/WaveletVariationIto.lean`](lean/WaveletVariationIto.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Purba Das and Céline Esser ([arXiv:2612.01560](https://arxiv.org/abs/2612.01560), *Generalized `p`-th variation and wavelets*) characterize generalized `p`-th variation along refining partition sequences via weighted `ℓ^p` norms of fixed wavelet coefficients and establish a partition-independent pathwise Itô formula.

## Our Verified Contribution

1. **Exact Dyadic Haar-Wavelet QV Refinement Identity & Partition-Independent Pathwise Discrete Itô Formula (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) single-cell Haar refinement `2 ((m - a)^2 + (b - m)^2) = (b - a)^2 + (2m - a - b)^2`; (b) exact arbitrary-partition multiscale identity `2 * fineQV L = coarseQV L + haarDetailSq L` for EVERY finite dyadic refinement `L : List (Int × Int × Int)`; and (c) exact partition-independent pathwise discrete Itô formula `X_T^2 - X_0^2 = 2 * itoInt X_0 xs + pathQV X_0 xs` for EVERY initial state `X_0 : Int` and EVERY finite path `xs : List Int`!
2. **264-Check 5-Level Dyadic Haar-Wavelet & Pathwise Itô Audit (Python `0/0/0`):** Audits 120 5-scale dyadic refinement & closed-form multiscale telescoping checks (`QV_J = 2^{-J} QV_0 + ∑ 2^{-(J-j)} D_j`) and 144 partition-independent pathwise Itô checks.

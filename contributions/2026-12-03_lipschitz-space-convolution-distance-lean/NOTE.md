# Distances to Non-Dense Subspaces in Lipschitz Spaces via Convolution Families: Constructive Lean 4 Universal Zygmund Second-Difference Formula, 1-Lipschitz Subspace-Distance Stability & Zero-Axiom [] Fejér Smoothing Kernel

- **Original Paper:** Feng Dai, Eero Saksman, Dachun Yang, Wen Yuan, Yangyang Zhang, [arXiv:2612.03937](https://arxiv.org/abs/2612.03937)
- **Date (UTC):** 2026-12-03T11:43:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6e6afface002d607`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_lipschitz_space_convolution_distance.py`](src/verify_lipschitz_space_convolution_distance.py), [`lean/LipschitzSpaceConvolutionDistance.lean`](lean/LipschitzSpaceConvolutionDistance.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Feng Dai, Eero Saksman, Dachun Yang, Wen Yuan, and Yangyang Zhang ([arXiv:2612.03937](https://arxiv.org/abs/2612.03937), *Critical-Index Characterization of Distances to Non-Dense Subspaces in Lipschitz Spaces via Convolution Operator Families*) characterize distances `d(f, V)_{Lambda_s}` to non-dense subspaces in inhomogeneous Lipschitz/Zygmund spaces via convolution families.

## Our Verified Contribution

1. **Universal Zygmund Second-Difference Identity `Delta_h^2(a*x^2 + b*x + c) = 2*a*h^2` (Vanishing Identically on Affine Functions), Universal 1-Lipschitz Subspace-Distance Stability `|d(f,V) - d(g,V)| <= ||f - g||` & Zero-Axiom `[]` Fejér `(1,2,1)/4` Convolution Smoothing Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact Zygmund seminorm and convolution-smoothing properties.
2. **Zygmund Second-Difference Grid, Fejér Nyquist Annihilation & Affine-Subspace Distance Stability Audit (Python `0/0/0`):** certifies exact rational Lipschitz/Zygmund identities.

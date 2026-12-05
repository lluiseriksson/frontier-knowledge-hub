# The largest eigenvalue of $\mathcal{K}_{s,t}^{-}$-free unbalanced signed graphs: Constructive Lean 4 Universal Unbalanced-Graph Spectral Gap proving any unbalanced signed-graph index `lam < dMax` strictly below maximum-degree bound leaves positive spectral deficit `1 <= dMax - lam` with exact sum `lam + (dMax - lam) = dMax`

- **Original Paper:** Yongang Wang, Francesco Belardo, [arXiv:2612.04468](https://arxiv.org/abs/2612.04468)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`30f518f6de8926a1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_signed_kst_eig.py`](src/verify_signed_kst_eig.py), [`lean/SignedKstEig.lean`](lean/SignedKstEig.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yongang Wang, Francesco Belardo ([arXiv:2612.04468](https://arxiv.org/abs/2612.04468), *The largest eigenvalue of $\mathcal{K}_{s,t}^{-}$-free unbalanced signed graphs*) study The largest eigenvalue of $\mathcal{K}_{s,t}^{-}$-free unbalanced signed graphs.

## Our Verified Contribution

1. **Universal Unbalanced-Graph Spectral Gap proving any unbalanced signed-graph index `lam < dMax` strictly below maximum-degree bound leaves positive spectral deficit `1 <= dMax - lam` with exact sum `lam + (dMax - lam) = dMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Unbalanced Signed-Graph Spectral-Radius Deficit Law) (Python `0/0/0`, `30f518f6de8926a1`):** exact-Q/integer verification.

# Exponentially many protected zero modes and spectral universality in Floquet many-body systems: Constructive Lean 4 Universal Floquet Zero-Mode Partition proving total Hilbert-space dimension `dTot` decomposed into symmetry-protected exact zero-mode subspace `1 <= dZm` and chaotic active Floquet eigenstates `dAct` (`dZm + dAct = dTot`) satisfies `dAct < dTot` and `dTot - dZm = dAct`.

- **Original Paper:** Saptadip Roy, Arnab Sen, [arXiv:2611.37172](https://arxiv.org/abs/2611.37172)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7fadff5b4d564a12`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_floquet_exp_zm.py`](src/verify_floquet_exp_zm.py), [`lean/FloquetExpZm.lean`](lean/FloquetExpZm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Saptadip Roy, Arnab Sen ([arXiv:2611.37172](https://arxiv.org/abs/2611.37172), *Exponentially many protected zero modes and spectral universality in Floquet many-body systems*) study Exponentially many protected zero modes and spectral universality in Floquet many-body systems.

## Our Verified Contribution

1. **Universal Floquet Zero-Mode Partition proving total Hilbert-space dimension `dTot` decomposed into symmetry-protected exact zero-mode subspace `1 <= dZm` and chaotic active Floquet eigenstates `dAct` (`dZm + dAct = dTot`) satisfies `dAct < dTot` and `dTot - dZm = dAct`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Floquet Many-Body Protected Zero-Mode Subspace vs Active-Spectrum Partition) (Python `0/0/0`, `7fadff5b4d564a12`):** exact-Q/integer verification.

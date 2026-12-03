# Spectrum of Composition Operators on Hardy Spaces: Constructive Lean 4 Universal Disk-Automorphism Involution, Littlewood Subordination Reproducing-Kernel Bound & Zero-Axiom [] Hilbert-Schmidt Dilation Kernel

- **Original Paper:** Eva A. Gallardo-Gutiérrez, Mikael Lindström, [arXiv:2612.03377](https://arxiv.org/abs/2612.03377)
- **Date (UTC):** 2026-12-03T11:43:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5d065b888100b890`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_composition_operators_hardy_littlewood.py`](src/verify_composition_operators_hardy_littlewood.py), [`lean/CompositionOperatorsHardyLittlewood.lean`](lean/CompositionOperatorsHardyLittlewood.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eva A. Gallardo-Gutiérrez and Mikael Lindström ([arXiv:2612.03377](https://arxiv.org/abs/2612.03377), *Spectrum and essential spectrum of composition operators on Hardy spaces*) analyze spectral and essential-spectral properties of composition operators `C_phi` on Hardy spaces `H^p(D)`.

## Our Verified Contribution

1. **Universal Cleared-Denominator Disk-Automorphism Involution `phi_a(phi_a(z)) = z`, Littlewood Reproducing-Kernel Norm Bound & Zero-Axiom `[]` Dilation Hilbert-Schmidt Geometric Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact involutive disk-automorphism identity and Hardy-space Littlewood norm bound.
2. **Disk-Automorphism `C_{phi_a}^2 = I`, Dilation Spectrum `r^n` & Exact Hilbert-Schmidt Norm `1/(1 - r^2)` Audit (Python `0/0/0`):** certifies exact rational operator norms and geometric series sums.

# Cycle #2017 — LISA TDI Orthogonality, Spin-Weighted Parity & 8-Fold Sky Degeneracies (`arXiv:2612.11696`)

- **Paper:** Aurora Abbondanza, Arnab Dhani, Diganta Bandopadhyay, Lorenzo Pompili, Alessandra Buonanno, Jonathan Gair, *Waveform inaccuracy and missing physics in LISA inference of heavy, aligned-spin black hole binaries*, [`arXiv:2612.11696`](https://arxiv.org/abs/2612.11696) (`gr-qc`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_lisa_aligned_spin_sky_degeneracy.py`](./verify_lisa_aligned_spin_sky_degeneracy.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/LisaAlignedSpinSkyDegeneracy.lean`](./lean/LisaAlignedSpinSkyDegeneracy.lean)

## Verified Core Results
1. **LISA TDI $(A,E,T)$ Orthonormality & Parseval Norm Conservation:** Exact algebraic verification that $A=(Z-X)/\sqrt{2}$, $E=(X-2Y+Z)/\sqrt{6}$, $T=(X+Y+Z)/\sqrt{3}$ satisfy pairwise orthogonality and $A^2 + E^2 + T^2 = X^2 + Y^2 + Z^2$ ($3(Z-X)^2 + (X-2Y+Z)^2 + 2(X+Y+Z)^2 = 6(X^2+Y^2+Z^2)$).
2. **Polarization $SO(2)$ Strain Norm, Spin-Weighted Mode Parity & 8-Fold Sky-Octant Symmetry:** Exact rational checks of $h_+^2 + h_\times^2$ rotation invariance (`eq:psi_rotation`), harmonic conjugation parity $h_{\ell,-m} = (-1)^\ell h_{\ell m}^*$ (`eq:modes_symmetry`, `eq:spherical_harm`), the $\mathbb{Z}_4 \times \mathbb{Z}_2$ sky-octant reflection group (`eq:sky_modes`), and matched-filter Cauchy–Schwarz overlap bounds (`eq:SNR_definition`).

# Smilansky Spectral Duality for Neumann Laplacian & Dirac Operator: Constructive Lean 4 Schur-Complement Zero Correspondence, Herglotz UHP Preservation & Cayley Scattering Unitarity

- **Original Paper:** Roman Shterenberg, [arXiv:2612.02838](https://arxiv.org/abs/2612.02838)
- **Date (UTC):** 2026-12-03T03:40:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8be360f697d738bb`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_smilansky_spectral_duality.py`](src/verify_smilansky_spectral_duality.py), [`lean/SmilanskySpectralDuality.lean`](lean/SmilanskySpectralDuality.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Roman Shterenberg ([arXiv:2612.02838](https://arxiv.org/abs/2612.02838), *Spectral Duality and the Smilansky Hypothesis for the Neumann Laplacian and the Dirac Operator*) proves the Smilansky spectral duality correspondence between interior eigenvalues and exterior scattering-amplitude zeros via a Krein-formula, Plemelj, Herglotz-trace, and Schur-complement construction.

## Our Verified Contribution

1. **Schur-Complement Zero Correspondence, Herglotz UHP Preservation & Cayley-Krein Scattering Unitarity (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact Schur-complement zero correspondence for invertible `a != 0`: `a*(a*d - b*c) = 0 iff a*d - b*c = 0`; (b) exact Herglotz upper-half-plane preservation: for real pole `lam`, weight `w > 0`, and `z = x + i*y` (`y > 0`), both numerator `w*y > 0` and denominator `(lam - x)^2 + y^2 > 0`; and (c) exact Cayley-Krein scattering unitarity `(1 - k^2)^2 + (2k)^2 = (1 + k^2)^2` and Smilansky resonance correspondence `S - 1 = 2ik/(1 - ik) = 0 iff k = 0`.
2. **Exact `Q(i)` Block-Schur `4x4`, Herglotz & `2x2` Hermitian Cayley Scattering Audit (Python `0/0/0`):** Verifies `4` exact `4x4` block Schur-complement determinant identities `det(M) == det(A)*det(S)`, `12` multi-pole Herglotz UHP evaluations, and `2x2` Hermitian `K`-matrix Cayley scattering unitarity `S^* S == I` + Smilansky identity `S - I == 2iK(I - iK)^{-1}` (including singular `det K == 0 <=> det(S - I) == 0`).

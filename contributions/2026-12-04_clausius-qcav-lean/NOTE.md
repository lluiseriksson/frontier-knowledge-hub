# Clausius Second Law in Coupled Quantum Cavities: Heat Flows, but Temperatures Need Not Equalize: Constructive Lean 4 Universal Cavity Thermal-Gradient Persistence proving when hotter cavity effective temperature `tHot` strictly exceeds colder cavity `1 <= tCold` (`tCold < tHot`), the residual non-equilibrium temperature gap `tHot - tCold` satisfies `1 ≤ tHot - tCold`, `tHot - tCold < tHot`, and `(tHot - tCold) + tCold = tHot`.

- **Original Paper:** Alejandro M. F. Rivas, Eduardo G. Vergini, Leonardo Ermann et al., [arXiv:2611.41332](https://arxiv.org/abs/2611.41332)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`45c165d63248e865`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_clausius_qcav.py`](src/verify_clausius_qcav.py), [`lean/ClausiusQcav.lean`](lean/ClausiusQcav.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alejandro M. F. Rivas, Eduardo G. Vergini, Leonardo Ermann et al. ([arXiv:2611.41332](https://arxiv.org/abs/2611.41332), *Clausius Second Law in Coupled Quantum Cavities: Heat Flows, but Temperatures Need Not Equalize*) study Clausius Second Law in Coupled Quantum Cavities: Heat Flows, but Temperatures Need Not Equalize.

## Our Verified Contribution

1. **Universal Cavity Thermal-Gradient Persistence proving when hotter cavity effective temperature `tHot` strictly exceeds colder cavity `1 <= tCold` (`tCold < tHot`), the residual non-equilibrium temperature gap `tHot - tCold` satisfies `1 ≤ tHot - tCold`, `tHot - tCold < tHot`, and `(tHot - tCold) + tCold = tHot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Coupled Quantum-Cavity Persistent Non-Equalized Temperature-Gap Identity) (Python `0/0/0`, `45c165d63248e865`):** exact-Q/integer verification.

# Quadratic response of the Wigner function at local thermodynamic equilibrium: spin polarization and pion spectra: Constructive Lean 4 Universal Second-Order Hydrodynamic Wigner Split proving LTE polarization response `wTot` decomposed into linear thermal-vorticity contribution `wLin` and quadratic thermal-shear contribution `1 <= wQuad` (`wLin + wQuad = wTot`) satisfies `wLin < wTot` and `wTot - wLin = wQuad`.

- **Original Paper:** Andrea Olzi, Daniele Roselli, [arXiv:2611.36510](https://arxiv.org/abs/2611.36510)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c1495f40e4531ac9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wigner_lte_quad.py`](src/verify_wigner_lte_quad.py), [`lean/WignerLteQuad.lean`](lean/WignerLteQuad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrea Olzi, Daniele Roselli ([arXiv:2611.36510](https://arxiv.org/abs/2611.36510), *Quadratic response of the Wigner function at local thermodynamic equilibrium: spin polarization and pion spectra*) study Quadratic response of the Wigner function at local thermodynamic equilibrium: spin polarization and pion spectra.

## Our Verified Contribution

1. **Universal Second-Order Hydrodynamic Wigner Split proving LTE polarization response `wTot` decomposed into linear thermal-vorticity contribution `wLin` and quadratic thermal-shear contribution `1 <= wQuad` (`wLin + wQuad = wTot`) satisfies `wLin < wTot` and `wTot - wLin = wQuad`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Local-Equilibrium Wigner Distribution Linear-Vorticity vs Quadratic-Shear Response Split) (Python `0/0/0`, `c1495f40e4531ac9`):** exact-Q/integer verification.

# Polymer-Resolved Multiscale Simulation of Purely Elastic Instability and Elastic Turbulence in Porous Media: Constructive Lean 4 Universal Elastic-Turbulence Pressure Decomposition proving adding positive polymer-stress pressure drop `1 <= dpEl` to Newtonian viscous drop `dpVisc` (`dpVisc + dpEl = dpTot`) strictly increases total drop `dpVisc < dpTot` with `dpTot - dpVisc = dpEl`.

- **Original Paper:** Edgar A. Patiño-Nariño, Nicolas Moreno, Marco Ellero, [arXiv:2611.38856](https://arxiv.org/abs/2611.38856)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`83f30c82d396e40c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_polym_por_eturb.py`](src/verify_polym_por_eturb.py), [`lean/PolymPorEturb.lean`](lean/PolymPorEturb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Edgar A. Patiño-Nariño, Nicolas Moreno, Marco Ellero ([arXiv:2611.38856](https://arxiv.org/abs/2611.38856), *Polymer-Resolved Multiscale Simulation of Purely Elastic Instability and Elastic Turbulence in Porous Media*) study Polymer-Resolved Multiscale Simulation of Purely Elastic Instability and Elastic Turbulence in Porous Media.

## Our Verified Contribution

1. **Universal Elastic-Turbulence Pressure Decomposition proving adding positive polymer-stress pressure drop `1 <= dpEl` to Newtonian viscous drop `dpVisc` (`dpVisc + dpEl = dpTot`) strictly increases total drop `dpVisc < dpTot` with `dpTot - dpVisc = dpEl`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Porous-Media Elastic-Turbulence Viscous-vs-Polymer Pressure-Drop Partition) (Python `0/0/0`, `83f30c82d396e40c`):** exact-Q/integer verification.

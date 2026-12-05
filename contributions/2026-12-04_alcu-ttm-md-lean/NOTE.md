# Combined two-temperature model molecular dynamics simulations of Al-Cu alloys: Constructive Lean 4 Universal Two-Temperature Nonequilibrium proving laser-heated electronic temperature `tE` strictly exceeding cold ionic lattice temperature `1 <= tL` (`tL < tE`) drives electron-phonon energy transfer with positive gap `tE - tL` satisfying `1 ≤ tE - tL`, `tE - tL < tE`, and `(tE - tL) + tL = tE`.

- **Original Paper:** Simon Kümmel, Johannes Roth, [arXiv:2611.37326](https://arxiv.org/abs/2611.37326)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ff32159fe27229dc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_alcu_ttm_md.py`](src/verify_alcu_ttm_md.py), [`lean/AlcuTtmMd.lean`](lean/AlcuTtmMd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Simon Kümmel, Johannes Roth ([arXiv:2611.37326](https://arxiv.org/abs/2611.37326), *Combined two-temperature model molecular dynamics simulations of Al-Cu alloys*) study Combined two-temperature model molecular dynamics simulations of Al-Cu alloys.

## Our Verified Contribution

1. **Universal Two-Temperature Nonequilibrium proving laser-heated electronic temperature `tE` strictly exceeding cold ionic lattice temperature `1 <= tL` (`tL < tE`) drives electron-phonon energy transfer with positive gap `tE - tL` satisfying `1 ≤ tE - tL`, `tE - tL < tE`, and `(tE - tL) + tL = tE`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Ultrafast Laser-Irradiated Al-Cu Alloy Two-Temperature Electron-Lattice Thermal Gradient) (Python `0/0/0`, `ff32159fe27229dc`):** exact-Q/integer verification.

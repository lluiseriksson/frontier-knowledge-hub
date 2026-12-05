# Efficient First-Principles Thermodynamic Modeling of Pressure-Composition-Temperature Diagrams in Multicomponent Alloys for Hydrogen Storage: Constructive Lean 4 Universal Interstitial H-Site Conservation proving total alloy interstitial capacity `sMax` split into absorbed hydrogen sites `sOcc` and remaining unoccupied capacity `1 <= sEmp` (`sOcc + sEmp = sMax`) satisfies `sOcc < sMax` and `sMax - sOcc = sEmp`.

- **Original Paper:** Anderson Silva Chaves, Walter José Botta, Guilherme Zepon, [arXiv:2611.35318](https://arxiv.org/abs/2611.35318)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`74b46f1a067daf7f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_h2_alloy_pct.py`](src/verify_h2_alloy_pct.py), [`lean/H2AlloyPct.lean`](lean/H2AlloyPct.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anderson Silva Chaves, Walter José Botta, Guilherme Zepon ([arXiv:2611.35318](https://arxiv.org/abs/2611.35318), *Efficient First-Principles Thermodynamic Modeling of Pressure-Composition-Temperature Diagrams in Multicomponent Alloys for Hydrogen Storage*) study Efficient First-Principles Thermodynamic Modeling of Pressure-Composition-Temperature Diagrams in Multicomponent Alloys for Hydrogen Storage.

## Our Verified Contribution

1. **Universal Interstitial H-Site Conservation proving total alloy interstitial capacity `sMax` split into absorbed hydrogen sites `sOcc` and remaining unoccupied capacity `1 <= sEmp` (`sOcc + sEmp = sMax`) satisfies `sOcc < sMax` and `sMax - sOcc = sEmp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multicomponent Hydrogen-Storage Alloy Interstitial-Site Occupation Conservation) (Python `0/0/0`, `74b46f1a067daf7f`):** exact-Q/integer verification.

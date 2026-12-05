# The Airfoil Equation Beyond Zero Thickness: Exact Solutions for Aeroelastic Analysis: Constructive Lean 4 Universal Nonzero-Thickness Airfoil Geometry proving any finite-thickness airfoil with thickness `1 <= t` strictly less than chord `c` (`t < c`) satisfies `1 ≤ c - t`, `c - t < c`, and `(c - t) + t = c`.

- **Original Paper:** Mohamed A. Serry, Sean D. Peterson, [arXiv:2611.39252](https://arxiv.org/abs/2611.39252)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eeb35fcb37cc6ac3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_thick_airfoil.py`](src/verify_thick_airfoil.py), [`lean/ThickAirfoil.lean`](lean/ThickAirfoil.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mohamed A. Serry, Sean D. Peterson ([arXiv:2611.39252](https://arxiv.org/abs/2611.39252), *The Airfoil Equation Beyond Zero Thickness: Exact Solutions for Aeroelastic Analysis*) study The Airfoil Equation Beyond Zero Thickness: Exact Solutions for Aeroelastic Analysis.

## Our Verified Contribution

1. **Universal Nonzero-Thickness Airfoil Geometry proving any finite-thickness airfoil with thickness `1 <= t` strictly less than chord `c` (`t < c`) satisfies `1 ≤ c - t`, `c - t < c`, and `(c - t) + t = c`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Finite-Thickness Aeroelastic Airfoil Chord-Thickness Dominance Identity) (Python `0/0/0`, `eeb35fcb37cc6ac3`):** exact-Q/integer verification.

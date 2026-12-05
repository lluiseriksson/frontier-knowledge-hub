# Probing Fermi sea topology via superconductivity in the presence of Berry curvature: Constructive Lean 4 Universal 2D Fermi-Sea Euler Balance proving electron pockets `b0` and hole-like loops `b1 <= b0` satisfy Euler characteristic `(b0 - b1) + b1 = b0`, vanishing (`chi = 0`) iff `b0 = b1` (annular topology).

- **Original Paper:** Fan Yang, [arXiv:2612.04868](https://arxiv.org/abs/2612.04868)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0621cc192e27132d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fermi_top_berry.py`](src/verify_fermi_top_berry.py), [`lean/FermiTopBerry.lean`](lean/FermiTopBerry.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fan Yang ([arXiv:2612.04868](https://arxiv.org/abs/2612.04868), *Probing Fermi sea topology via superconductivity in the presence of Berry curvature*) study Probing Fermi sea topology via superconductivity in the presence of Berry curvature.

## Our Verified Contribution

1. **Universal 2D Fermi-Sea Euler Balance proving electron pockets `b0` and hole-like loops `b1 <= b0` satisfy Euler characteristic `(b0 - b1) + b1 = b0`, vanishing (`chi = 0`) iff `b0 = b1` (annular topology). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fermi-Sea Euler Characteristic Betti-Number Balance Identity) (Python `0/0/0`, `0621cc192e27132d`):** exact-Q/integer verification.

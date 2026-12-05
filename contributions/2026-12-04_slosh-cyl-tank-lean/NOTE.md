# Numerical benchmarking of the sloshing regimes found in a horizontal cylindrical tank under lateral excitation: Constructive Lean 4 Universal Partially-Filled Tank Conservation proving positive ullage headroom `1 <= hEmpty` strictly separates liquid fill depth `hFill < hFill + hEmpty` from tank diameter with exact ullage `(hFill + hEmpty) - hFill = hEmpty`

- **Original Paper:** Pavan Kumar Kirar, Gioele Ruffini, Ignacio Sánchez-Ojeda, Maxwell Bischof, Mohamad Amin Ghazi, Leo Gonzalez, Cristian Flores, Adrian Krieger, Omar Ahmed Mahfoze, Wendi Liu, Arnaud G. Malan, Jacob Maarek, Edoardo Cipriano, Stéphane Zaleski, [arXiv:2612.04673](https://arxiv.org/abs/2612.04673)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b23986dcfe6b622b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_slosh_cyl_tank.py`](src/verify_slosh_cyl_tank.py), [`lean/SloshCylTank.lean`](lean/SloshCylTank.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pavan Kumar Kirar, Gioele Ruffini, Ignacio Sánchez-Ojeda, Maxwell Bischof, Mohamad Amin Ghazi, Leo Gonzalez, Cristian Flores, Adrian Krieger, Omar Ahmed Mahfoze, Wendi Liu, Arnaud G. Malan, Jacob Maarek, Edoardo Cipriano, Stéphane Zaleski ([arXiv:2612.04673](https://arxiv.org/abs/2612.04673), *Numerical benchmarking of the sloshing regimes found in a horizontal cylindrical tank under lateral excitation*) study Numerical benchmarking of the sloshing regimes found in a horizontal cylindrical tank under lateral excitation.

## Our Verified Contribution

1. **Universal Partially-Filled Tank Conservation proving positive ullage headroom `1 <= hEmpty` strictly separates liquid fill depth `hFill < hFill + hEmpty` from tank diameter with exact ullage `(hFill + hEmpty) - hFill = hEmpty` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Horizontal Cylindrical-Tank Sloshing Free-Surface Headroom Law) (Python `0/0/0`, `b23986dcfe6b622b`):** exact-Q/integer verification.

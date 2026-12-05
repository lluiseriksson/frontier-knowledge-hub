# Sweep #6144 — Numerical benchmarking of the sloshing regimes found in a horizontal cylindrical tank under lateral excitation: Constructive Lean 4 Universal Partially-Filled Tank Conservation proving positive ullage headroom `1 <= hEmpty` strictly separates liquid fill depth `hFill < hFill + hEmpty` from tank diameter with exact ullage `(hFill + hEmpty) - hFill = hEmpty` (`arXiv:2612.04673`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Pavan Kumar Kirar, Gioele Ruffini, Ignacio Sánchez-Ojeda, Maxwell Bischof, Mohamad Amin Ghazi, Leo Gonzalez, Cristian Flores, Adrian Krieger, Omar Ahmed Mahfoze, Wendi Liu, Arnaud G. Malan, Jacob Maarek, Edoardo Cipriano, Stéphane Zaleski ([arXiv:2612.04673](https://arxiv.org/abs/2612.04673))
- **Contribution:** `contributions/2026-12-04_slosh-cyl-tank-lean` (#5931)
- **Verification:** Python `0/0/0` (`b23986dcfe6b622b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Partially-Filled Tank Conservation proving positive ullage headroom `1 <= hEmpty` strictly separates liquid fill depth `hFill < hFill + hEmpty` from tank diameter with exact ullage `(hFill + hEmpty) - hFill = hEmpty` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Horizontal Cylindrical-Tank Sloshing Free-Surface Headroom Law) (`0/0/0`):** exact arithmetic audit (`b23986dcfe6b622b`).

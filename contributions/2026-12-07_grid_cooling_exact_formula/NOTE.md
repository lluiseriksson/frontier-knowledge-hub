# Cycle 1418 — Exact Cooling Number of Rectangular Grids

- **arXiv ID**: `2612.06458` (`math.CO`)
- **Author**: Anthony Bonato
- **Title**: *How to cool a grid*

## Key Mathematical Structure
1. **Triangular Index & Simplicial Isoperimetric Profile (`lem:rectangleprofile`)**: With triangular numbers `T_j = j(j+1)/2` and index `\rho(s)` (`T_{\rho(s)-1} < s \le T_{\rho(s)}`), the external vertex-isoperimetric profile on the `m \times n` grid (`1 \le m \le n`) is exactly `\Phi_{G(m, n)}(s) = \min\{m, \rho(s) + 1, \rho(mn - s)\}`.
2. **Forward & Backward Cooling Recurrences (`eq:uv`)**: Starting from `u_1 = v_1 = 1`, `u_{j+1} = u_j + \rho(u_j) + 2` and `v_{j+1} = v_j + \rho(v_j + 1) + 2`, with transition offset `D_m = (m + 1)(a + b) - u_a - v_b` (for example `m = 5 \implies a = 3, b = 3, u_3 = 9, v_3 = 10, D_5 = 17`).
3. **Exact Rectangular Cooling Formula (`thm:rectexact`)**: For all `1 \le m \le n`, the exact graph cooling number is `\mathrm{CL}(P_m \square P_n) = \lfloor (mn + D_m) / (m + 1) \rfloor` (`P_1 \square P_n \implies \lfloor (n + 2) / 2 \rfloor`, `P_6 \square P_6 \implies 8`).

## Exact & Lean Verification Artifacts
- Exact Python verifier (exact BFS simplicial/cooling simulation on `P_m x P_n` & `D_m` identity, zero float): [verify_grid_cooling_exact_formula.py](verify_grid_cooling_exact_formula.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [GridCoolingExactFormula.lean](lean/GridCoolingExactFormula.lean)

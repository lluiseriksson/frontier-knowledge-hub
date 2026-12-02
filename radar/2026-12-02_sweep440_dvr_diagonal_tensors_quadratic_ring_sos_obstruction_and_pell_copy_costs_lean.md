# Sweep #440 — Coefficient-Space Computation & Arithmetic Tensor Complexity: Pure-Algebraic Z[sqrt(2)] SOS Proof of the DVR Diagonal Obstruction (src:2.11 & src:2.12) & Exact Pell Copy-Cost Bounds (`arXiv:2612.00999`)

- **Date (UTC):** 2026-12-02T21:09:28Z
- **Original author(s):** Karthik Sheshadri ([arXiv:2612.00999](https://arxiv.org/abs/2612.00999))
- **Contribution:** `contributions/2026-12-02_dvr-diagonal-tensors-quadratic-ring-sos-obstruction-and-pell-copy-costs-lean` (#423)
- **Verification:** Python `0/0/0` (`e0bba7a0f7edba42`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Calculus-Free `Z[sqrt(2)]` SOS & Norm Proof (`4/4`, `0 Classical.choice`, `2` axiom-free):** proves `(1+sqrt(2))(v^2+u^2) - 2v(v+u) = (1+sqrt(2))*(u - (sqrt(2)-1)*v)^2` AND exact norm identity `2*(u^2+v^2)^2 - (u^2-2uv-v^2)^2 = (u^2+2uv-v^2)^2 >= 0` for all `u, v : Int`, ZERO-AXIOM attainment at `theta = sqrt(2)-1` vs `1` at both field endpoints (`src:2.12`), Pell norm law `Q_n^2 - 2 P_n^2 = (-1)^n`, and ZERO-AXIOM integer copy-cost bounds `c_V(1)>=2, c_V(10)>=7, c_V(20)>=44, c_V(30)>=284`.
  - **Exact Pure-Integer Pell & General `src:2.11` Audit:** verifies `252` SOS grid points, exact integer ceiling lower bounds for `n = 1..30` with Pell-convergent gap `< 10^{-16}` at `n = 12`, and `28` general `(a, b)` DVR diagonal pairs (`1 <= a < b <= 8`) (`0/0/0`).

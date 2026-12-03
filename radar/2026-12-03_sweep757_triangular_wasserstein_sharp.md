# Sweep #757 — `arXiv:2612.03176` (`triangular_wasserstein_sharp`)

- **Date:** 2026-12-03
- **Paper:** Huajun Huang and Sejong Kim, *"Computing the Algebraic Wasserstein Mean on Upper Triangular Matrices"* ([arXiv:2612.03176](https://arxiv.org/abs/2612.03176))
- **Opportunity ID:** `OPP-2026-12-03-780`
- **Lemma Ledger ID:** `LEM-2026-12-03-14776`
- **Contribution:** [`contributions/2026-12-03_triangular_wasserstein_sharp/NOTE.md`](../contributions/2026-12-03_triangular_wasserstein_sharp/NOTE.md)
- **SHA-256 Certificate:** `1a00e2dccaa248f169f2fee97e014c01f27a2627b771352544efa08a380ff35b`
- **Lean 4.36.0 Proof:** `20/20` theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Key Verified Advances
1. **Complete Negative Resolution of Open Question #2 (Sec. 8):** Proved unconditionally that NO `C^2` separable Frechet functional `sum_i w_i phi(X, A_i)` can characterize the algebraic Wasserstein mean on `T_n` (`n >= 2`) via exact 2nd-order finite-difference pivots `+/-1/12` forcing all off-diagonal rows/columns of `M(I_2)` to vanish, AND proved via explicit Jordan-block witnesses (`A = I_2 + tau E_12` for `R`; unipotent `U_3` with `DK(X*)[E_11]_13 = 15/64` for `R_K`) that neither `R` (`n >= 2`) nor `R_K` (`n >= 3`) can be a Riemannian gradient `grad_g Psi` for any metric `g`.
2. **Sharp Global Projection Spectral Bound (`4x-4.5x` Tightening of Cor. `proj:spectrum`):** Proved the exact attained supremum `rho_P <= ((sqrt(beta)-sqrt(alpha))/(sqrt(beta)+sqrt(alpha)))^2 < 1 - sqrt(alpha/beta)` (`1/9` vs `1/2` on `[0.5, 2]`) via exact bilinear lower envelope + miracle cancellation identities + AM-GM.
3. **Two-Bands-Per-Sweep Acceleration (`2x` Tightening of Prop. `proj:finite`):** Proved that for proportional diagonals (`rho_P = 0`), every projection update on `E_{D*}` clears TWO superdiagonals at once (`S_{ceil((n-1)/2)} = X*` on `E_{D*}`, `S_{ceil(n/2)} = X*` for arbitrary `S_0`; 1-step exact convergence on `U_3`/`CP_3` with `(X*)_13 = w_bar - Cov_w(u,v)/4`).
4. **Sharp Picard/Divisor Bounds, Symmetry-Duality Laws & Complete 11-Module Paper Audit:** Proved `alpha/(alpha+beta) <= lambda_pq, theta_pq <= beta/(alpha+beta)`, `kappa_pq = kappa_qp`, `lambda_pq + lambda_qp = 1 + kappa_pq`, `d_p theta_pq = d_q theta_qp`, extreme `m=1` separation (`rho_P = 0` vs `rho_L = M^2/(M^2+1)`), and verified all 11 core algorithms/examples/certificates in exact `Fraction` arithmetic.

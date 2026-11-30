# Four-Pillar Weak-Coupling RG Barriers & Spectral-Gap Preservation for 4D Hypercubic Lattice Yang-Mills Theory

- **Standalone Public Repo:** https://github.com/lluiseriksson/ym-4d-hypercubic-rg-barriers
- **Companion Paper:** https://github.com/lluiseriksson/ym-multiscale-rg-gap (Contribution #21)
- **Verification Status:**
  - **Lean 4.36.0:** `lean/YM4DHypercubicRG.lean` — **24/24 theorems PASS** (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).
  - **AST-Pure Zero-Float Python Verifier:** `src/verify_ym_4d_hypercubic_rg.py` — **8/8 exact Z/Q SHA-256 certificates PASS** (`float_literals=0`, `float_calls=0`, `master_sha256=ea9542f25044cda6`).
  - **Adversarial Pytest Suite:** 15/15 PASS across live SU(2)/SU(3)/SU(4) gauge matrices, 4D hypercubes, O_h harmonics, and Symanzik transfer matrices.
  - **Compiled Manuscript:** `paper/main.pdf` (198 KB, Tectonic, 2 native vector `pgfplots` figures).

## Four Interlocking Mathematical Pillars

1. **Pillar I (Small-Field 4D Balaban B_2 Floor, Parity-Harmonic Schur O(g^4), Riccati-Thompson-Basel, & Connes-Kreimer M1-M3):**
   - Hodge-Woodbury floor on 4D `B_2 = {0,1}^4` (17/24 cubic-free plaquettes; `(258/1000) I_17 <= H_T <= (15/2) I_17`, `Tr(H_T^{-1}) = 179/12`); non-commutative `H_+ ! H_- = M_0 - D M_0^{-1} D` with `kappa(S_2, H_+ # H_-) = sqrt(1 + eta^4 / (4(1-eta^2))) = 1 + O(g^4)`; uniform-in-K Riccati-Thompson-Basel closure with amplification `(sqrt(1+gamma_max)+1)/2`; constructive Connes-Kreimer weighted antipode truncation `(phi_{<=m} o S) * phi = 0` on all nonempty forests of weight `<= m` (audited on 57 weighted trees).
2. **Pillar II (All-SU(N) Operator-Schur Frustration Gap, 4D Bianchi 9/5-Star, & Inductive Peeling Large-Field Peierls):**
   - Exact block-diagonal `S(U(k) x U(N-k))` kernel obstruction for `N >= 3`; unistochastic mixing-graph criterion `lambda_min(F) > 0 <=> lambda_2(L_mix) > 0`; sharp Operator-Schur sandwich attaining `1.000000` equality on SU(2), Weyl-Heisenberg SU(3) (`3`), and Clock-Hadamard SU(4) (`3 - sqrt(5)`); `K_4` 1-factorization doubling of the 4D volume-uniform covariant spectral gap floor from `1/16` to `1/8`; 4D Bianchi `9/5`-star barrier + minimal defect sizes `|Gamma| >= 6, 10`; inductive Haar plaquette-peeling (`N_indep = (d-1)(L^d-1)`) + Osterwalder-Seiler chessboard yielding unconditional 4D weak-coupling large-field Peierls bounds (`C_4(SU(2)) < 5`, `C_4(SU(3)) < 16`).
3. **Pillar III (All-N Single-Plaquette Wilson Trichotomy, SUSY-Darboux/Barta Staple Gaps, Pure-Linear-Area chi^2-SDPI, & Dobrushin Wall = 3):**
   - Complete trichotomy `N in {2,3}` vs `N = 4` vs `N >= 5` (center elements are strict local minima separated by `Delta V_N = cos(2pi/N) - ((N-2)/N) cos(pi/(N-2)) > 0`, causing exponential `C_P, C_LS` blowup for every `N >= 5`); global `lambda_1(nu_kappa) >= max(3/2, kappa/4)` via SUSY-Darboux/Barta vs antipodal `C_LS/C_P = Omega(kappa)` separation; universal single-link `W_1`-Dobrushin wall `= 3` (`x_* in [1.44, 1.45]`); pure-linear-area (`n = 10*beta`, zero `log beta`, zero Holley-Stroock) prior-free global `chi^2`-SDPI (`< 1/50`), Birkhoff-Sinkhorn (`< 1/4`), Christoffel-Super-Poincare (`Lambda = 2`), and linear Law-of-Total-Variance RG relaxation.
4. **Pillar IV (4D O_h Conservation Law, OS+Diagonal-RP Stencil Triangle T_{OS+diag}, All-SU(N) Luscher-Weisz Obstruction, & Amplitude-Free OS Continuum Survival):**
   - Exact nearest-slice conservation law `4*beta_4 - 10*alpha_4 + beta_6 = -4`; zero-axiom SOS & 17-term sorted certificates for `|H_6| <= |p|^6/16`; Link-RP + Diagonal-RP `O(a^2)`-isotropic triangle `T_{OS+diag}` (`v_1 = (1/4, 1/2, 1/4, 0)` beats Symanzik by `88/13 = 6.77x` in `L^inf` and `7.58x` in RMS; pure `D_4` beats Symanzik by `11x` in `L^inf` and `sqrt(71) = 8.43x` in RMS); 6-line all-SU(N) Luscher-Weisz temporal-rectangle RP obstruction; amplitude-free OS continuum mass-gap persistence + `>300x` tighter Chebyshev-Christoffel sub-gap exclusion.

## Strict Epistemic Honesty
No proof of the 4D continuum Clay Millennium Problem is claimed. Coupling single-cell `B_2` `O(g_k^4)` cancellation across boundary-linked 4D blocks, non-perturbative IR crossover without bulk phase transitions on `Z^4`, and interacting 4D rotational restoration remain open.

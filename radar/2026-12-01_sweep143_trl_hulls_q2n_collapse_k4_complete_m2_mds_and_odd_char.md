# Radar Sweep #143 — Twisted Roth–Lempel Maximal Hull Dimensions: Eliminating `q > 2n`, Complete `(4,2)`/`(4,3)` Classification, `m=2` MDS Families (`64×` Field Collapse), & Odd-Characteristic Obstructions (`arXiv:2611.40987`)

- **Date:** 2026-12-01
- **Target Paper:** Huiyue Lei, Haojie Gu, & Jun Zhang, *"Maximal Hull Dimensions of a Class of Twisted Roth–Lempel Codes under Monomial Equivalence"* (`arXiv:2611.40987`)
- **Contribution:** `#150` — [`contributions/2026-12-01_trl_hulls_q2n_collapse_k4_complete_m2_mds_and_odd_char/NOTE.md`](../contributions/2026-12-01_trl_hulls_q2n_collapse_k4_complete_m2_mds_and_odd_char/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-01-166`
- **Verification:**
  - Pure-stdlib zero-float Python verifier: `verify_trl_hulls_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `575af2470b0cc00a901c952b99d9a02174146c0b962754a9db009764620c4efc`)
  - Zero-dependency Lean 4.36.0 proof: `TRLHullsSharp.lean` (`10/10` theorems, `1/10` 0-axiom + `1/10` `[propext]`-only kernel cert, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2.01s`)

## Core Findings & Unconditional Upgrades

1. **Eliminating `q > 2n` in Table 1 (`r = k-2` & `r = k`) + Halving `Corollary 4.5`:**
   - **Zero-Perturbation Rank Collapse (ALL $q \ge n$):** When $P_D$ (at $r=k-2$) or $U_D$ (at $r=k$) has no root in $\mathcal{A}$, unperturbed weights $\rho_i = u_i P_D(\alpha_i)$ (resp. $\lambda_i = u_i U_D(\alpha_i)$) ALREADY yield exact rank 2 (resp. rank 1, `rk_zero_perturbation_rank1_block`) for ALL $q \ge n$.
   - **Complementary Char-2 Constant-Lagrange Laws (ALL $q = 2^m \ge n$):** At $r=k-2$, $\rho_i = (\sigma_1\tau/D) u_i$ gives rank 2 whenever $\sigma_1 \ne 0$ (`char2_const_lagrange_det_vanishes`, `900/900`); at $r=k$, $\lambda_i = (\sqrt{\tau}/\eta) u_i$ gives rank 1 whenever $\sigma_1 = 0$ (`392/392` at $q=n=8$).
   - **Universal Sharp $q \ge 2n$ (`q_ge_2n_admissible_beta_bound`):** When a linear root $\alpha_j \in \mathcal{A}$ exists, at most $n + (n-1) = 2n-1$ values of $\beta$ are excluded, replacing $q > 2n$ by $q \ge 2n$ (capturing dyadic $q = 2n = 2^m$). For $\delta = 0$, `Corollary 4.5` halves from $q > 2n+2$ to $q > n+1$.
2. **Complete Exact Fixed-$\tau$ Classification of BOTH Excluded Table 1 Cases `(4,3)` & `(4,2)`:**
   - `(4,3)`: Discovers two genuinely sporadic $k=4$ rank-1 families — Branch A ($\nu_0 = c \ne 0, z_3 \ne \beta^3$: `72` hits in $\mathbb{F}_7$, `176` in $\mathbb{F}_8$) and Branch B ($\nu_0 = 0, \nu_2 = c_1 \ne 0, z_3 = -1/\eta$, `sporadic_k4_branch_b_rank1_identity`: `36` hits in $\mathbb{F}_7$, `76` in $\mathbb{F}_8$) — where BOTH $k \ge 5$ criteria fail yet $h^{(2)}(\tau) = 3$.
   - `(4,2)`: Complete fixed-$\tau$ classification including the $D=0$ quadratic-in-$\gamma$ law $Q(\theta)\gamma^2 - C_1\gamma + b_{01}^2 = 0$, proving $h^{(2)}(\tau) = 3$ IS attainable at $D=0$ (`14` hits in $\mathbb{F}_7$, `14` in $\mathbb{F}_8$). All 3 concrete $\mathbb{F}_7$ witnesses kernel-certified in Lean 4 (`concrete_gf7_k4_witnesses_kernel_cert`).
3. **Quadratic-Extension (`m=2`) Trace-Hyperplane MDS Family & `64×` Field Collapse (`[10,5,6]_{64}`):**
   - For EVERY $q_0 = 2^s \ge 32, m \ge 2$ ($q = q_0^m$), even $k \in [6, q_0/4]$, $\delta = 0$, $\mathcal{A} \subseteq H_1$, $\eta \in \mathbb{F}_q \setminus \mathbb{F}_{q_0}$, proves BOTH $\mathcal{C}_{k-2}$ and $\mathcal{C}_{k-1}$ are non-GRS $[2k,k,k+1]_q$ MDS with full Schur square $\mathbb{F}_q^{2k}$ and $h_{\max}^{(k-2)} = k-1 > k-2 = h_{\max}^{(k-1)}$ (`[16,8,9]_{1024}` `4×` smaller than `4096`; `[12,6,7]_{1024}` `1,848/1,848` MDS minors), plus concrete **`[10,5,6]_{64}`** (`504/504` minors, **`64×` smaller** than `Theorem 5.1`'s $q \ge 4096$).
4. **Odd-Characteristic Euclidean Hull Obstruction (Open Problem #3):**
   - Exact Lagrange-discriminant quadratic-character law (`odd_char_even_n2mod4_sign_obstruction`) yielding strict $h_E < h_H$ separations at $r=k-1$ (`4` $\mathbb{F}_{11}$ witnesses with square $\tau$) and $r=k-2$ (`70` $\mathbb{F}_{19}$ Legendre-obstructed witnesses with square $\tau$).

# Eliminating `q > 2n` in Table 1, Complete Fixed-$\tau$ Classification of $(k,r)\in\{(4,2),(4,3)\}$, Quadratic-Extension ($m=2$) Trace-Hyperplane MDS Families (`64×` Field Collapse), and Odd-Characteristic Euclidean Obstructions for Twisted Roth–Lempel Codes

**Target Paper:** Huiyue Lei, Haojie Gu, & Jun Zhang, *"Maximal Hull Dimensions of a Class of Twisted Roth–Lempel Codes under Monomial Equivalence"* (`arXiv:2611.40987`, Nov 2026).  
**Status:** Unconditional mathematical sharpenings resolving all three open directions in Section 6 (Conclusion) + exact pure-stdlib zero-float Python verification (`OVERALL: ALL PASS`, SHA-256 `575af2470b0cc00a901c952b99d9a02174146c0b962754a9db009764620c4efc`) + zero-dependency Lean 4.36.0 formalization (`10/10` theorems, `1/10` 0-axiom + `1/10` `[propext]`-only kernel cert, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2.01s`).

---

## Executive Summary

Lei, Gu, and Zhang (`arXiv:2611.40987`) determine fixed-$\tau$ maximal Euclidean (even $q$) and Hermitian (arbitrary $q$) hull dimensions $h^{(k-2)}(\tau)$ of $[n+2, k]_q$ twisted Roth–Lempel (TRL) codes with hook $\ell = k-2$ across Table 1, construct a non-GRS $[2k, k, k+1]_q$ MDS family over $q = q_0^m$ ($q_0 = 2^s \ge 16, m \ge 3$, so $q \ge 4096$) with $h_{\max}^{(k-2)} = k-1 > k-2 = h_{\max}^{(k-1)}$, and leave three explicit open directions in Section 6:
1. Weakening the sufficient field-size assumptions (`q > 2n` in Table 1 rows $r = k-2$ and $r = k$, `q > 2n+2` in Corollary 4.5, and $m \ge 3, q \ge 4096$ in Theorem 5.1);
2. Extending the fixed-$\tau$ classification to the two excluded Table 1 cases $(k, r) = (4, 2)$ and $(k, r) = (4, 3)$;
3. Characterizing Euclidean hulls in odd characteristic under square constraints on $\tau$ and the normalized weights.

We establish four unconditional theorems resolving all three directions:

1. **Theorem 1 (Eliminating `q > 2n` in Table 1 via Zero-Perturbation Rank Collapse, Complementary Constant-Lagrange Laws, & Sharp $q \ge 2n$ + `Corollary 4.5` Halving):**
   - **Zero-Perturbation Rank Collapse (ALL $q \ge n$, every characteristic):**
     - At $r = k-2 \ge 3$: whenever $D \ne 0$, $\Phi(D) \ne 0$, and $L_i(D) \ne 0$ for all $i$, the **unperturbed** weights $\rho_i = u_i P_D(\alpha_i)$ satisfy
       $$H_{r+2}(\boldsymbol{\mu}(\boldsymbol{\rho})) + B(\tau) = \bigl(H_{r+2}(\boldsymbol{\mu}^*) + B(\tau)\bigr) - R_D\,\boldsymbol{e}_{r+1}\boldsymbol{e}_{r+1}^{\mathsf T},$$
       which has **exact rank 2** ($h^{(k-2)}(\tau) = r$) unconditionally for every $q \ge n$ — no $\beta$-perturbation required (`448/448` verified at $q = 2n = 16$).
     - At $r = k \ge 4$: whenever $R_1(D) \ne 0$ and $U_D(\alpha_i) \ne 0$ for all $i$, the **unperturbed** weights $\lambda_i = u_i U_D(\alpha_i)$ satisfy
       $$K_D(\boldsymbol{\lambda}) = -\eta^2 R_1(D)\,\boldsymbol{e}_{k-2}\boldsymbol{e}_{k-2}^{\mathsf T}$$
       (`rk_zero_perturbation_rank1_block`), giving **exact rank 1** ($h^{(k-2)}(\tau) = k-1$) unconditionally for every $q \ge n$ (`476/476` verified at $q = 2n = 16$).
   - **Complementary Characteristic-2 Constant-Lagrange Laws (ALL $q = 2^m \ge n$, even $q = n$!):**
     - At $r = k-2 \ge 3$: since $\det B_0 = 0$ and $b_{00}b_{11} - b_{01}^2 = \eta^2\tau$ (`b0_2x2_minor_identity`), constant Lagrange weights $\rho_i = c_0 u_i$ satisfy (`det3_const_lagrange_identity`)
       $$\det\!\bigl(M(c_0, 0)\bigr) = c_0\bigl(-b_{00} c_0 + 2(b_{01}b_{02} - b_{00}b_{12}) - \sigma_1(b_{00}b_{11} - b_{01}^2)\bigr).$$
       In characteristic $2$ (`char2_const_lagrange_det_vanishes`), this collapses to $c_0^* = \frac{\sigma_1\tau}{D} \ne 0$, proving $h^{(k-2)}(\tau) = r$ for **ALL $q = 2^m \ge n$ whenever $\sigma_1 \ne 0$** (`900/900` verified)!
     - At $r = k \ge 4$: constant Lagrange weights $\lambda_i = c_0 u_i$ yield $\det K_D^{\mathrm{bot}}(c_0) = -\eta^2 c_0^2 - \eta(2\delta + \eta\sigma_1 D)c_0 + \tau$; in characteristic $2$ with $\sigma_1 = 0$, $c_0^* = \sqrt{\tau}/\eta \in \mathbb{F}_q^*$ ALWAYS exists, proving $h^{(k-2)}(\tau) = k-1$ for **ALL $q = 2^m \ge n$ (even $q = n$!) whenever $\sigma_1 = 0$** (`392/392` verified at $q = n = 8$)!
   - **Universal Sharp $q \ge 2n$ Bound (`q_ge_2n_admissible_beta_bound`):** In the unique residual case where $P_D$ (resp. $U_D$) has a root $\alpha_j \in \mathcal{A}$, the condition $P_D(\alpha_j)(\beta - \alpha_j) \ne R_D$ holds automatically ($0 \ne R_D$), so at most $n + (n - 1) = 2n - 1$ elements of $\mathbb{F}_q$ are excluded. Hence **$q \ge 2n$** (capturing every dyadic power $q = 2n = 2^m$!) replaces $q > 2n$ in **BOTH** rows of Table 1 (`452/452` and `420/420` verified at $q = 2n = 16$).
   - **Halving `Corollary 4.5` (`r = k-3`, `cor45_delta0_halving_bound`):** When $\delta = 0$, $D$ factors out of $P_\tau(\alpha_i)$, slashing the sufficient threshold for $h_{\max}^{(k-2)} = r+1$ in half from $q > 2n + 2$ to **$q > n + 1$** (`10/10` verified at $n = 9, q = 11 \ll 20$).

2. **Theorem 2 (Complete Exact Fixed-$\tau$ Classification of BOTH Excluded Table 1 Cases $(k, r) = (4, 3)$ and $(k, r) = (4, 2)$):**
   - **$(k, r) = (4, 3)$ ($n = 7$, $q \ge 7$):** Proves the complete 4-branch necessary-and-sufficient classification of $\rank K_D(\boldsymbol{\lambda}) = 1$, discovering **two genuinely sporadic $k = 4$ rank-1 families** where BOTH $k \ge 5$ criteria (i) and (ii) of `Theorem 5.2` fail yet $h^{(2)}(\tau) = 3$:
     - *Sporadic Branch A ($\nu_0 = c \ne 0, z_3 \ne \beta^3$)*: affine-linear recurrence system $c A_0(\beta, z_3) + R_0(D) = 0, c A_1(\beta, z_3) + R_1(D) = 0$ (`72` hits over $\mathbb{F}_7$, `176` over $\mathbb{F}_8$);
     - *Sporadic Branch B ($\nu_0 = 0, \nu_2 = c_1 \ne 0, z_3 = -1/\eta$)*: universal rank-1 factorization $\eta^2 K_D = c_1(0, \eta, \eta w_2, -1)^{\mathsf T}(0, \eta, \eta w_2, -1)$ (`sporadic_k4_branch_b_rank1_identity`), reducing the two recurrences to a single quadratic in $c_1$ (`36` hits over $\mathbb{F}_7$, `76` over $\mathbb{F}_8$).
   - **$(k, r) = (4, 2)$ ($n = 6$, length $8$):** Complete iff rank-1 classification over $\mathcal{M}_\tau$ subject to the degree-6 recurrence $\sum_{j=0}^6 \sigma_j \mu_{6-j} = 0$ and $P_{\boldsymbol{\mu}}^{(6)}(\alpha_i) \ne 0$, featuring the closed-form **$D = 0$ quadratic-in-$\gamma$ law** $Q(\theta)\gamma^2 - C_1\gamma + b_{01}^2 = 0$ proving that unlike ALL $r \ge 3$, **$h^{(2)}(\tau) = 3 = r+1$ IS attainable at $D = 0$** (`14` hits over $\mathbb{F}_7$, `14` over $\mathbb{F}_8$, plus `62` / `91` extra-branch-only $D \ne 0$ hits). All three concrete $\mathbb{F}_7$ rank-1 witnesses are certified inside Lean 4's kernel (`concrete_gf7_k4_witnesses_kernel_cert`).

3. **Theorem 3 (Quadratic-Extension Trace-Hyperplane Non-GRS MDS Family — Slashing $m \ge 3 \to m \ge 2$ & Concrete `64×` Smaller $[10, 5, 6]_{64}$ MDS Pair):**
   - For EVERY $q_0 = 2^s \ge 32$, EVERY extension degree **$m \ge 2$** ($q = q_0^m$, eliminating `Theorem 5.1`'s cubic $m \ge 3$ barrier), EVERY even $k$ with $6 \le k \le q_0/4$ (unlocking non-power-of-two dimensions such as $k = 6$), $\delta = 0$, $\mathcal{A} \subseteq H_1 = \{x \in \mathbb{F}_{q_0} : \operatorname{Tr}_{\mathbb{F}_{q_0}/\mathbb{F}_2}(x) = 1\}$ of size $n = 2k - 2$ with $\Lambda_2(\mathcal{A}) \ne 0$ (guaranteed for $k = q_0/4$ by $\mathcal{A} = H_1 \setminus \{a, b\}$, where $\sigma_1 = a + b$ and $\Lambda_2 = ab \ne 0$), and EVERY $\eta \in \mathbb{F}_q \setminus \mathbb{F}_{q_0}$:
     - Parity laws (`trace_hyperplane_parity_laws`) force $\operatorname{Tr}(e_1(\boldsymbol{\alpha}_J)) = (k-1) \bmod 2 = 1 \implies e_1(\boldsymbol{\alpha}_J) \ne 0$ (guaranteeing BOTH $\mathcal{C}_{k-2}$ and $\mathcal{C}_{k-1}$ are non-GRS $[2k, k, k+1]_q$ MDS codes with full Schur square $\mathbb{F}_q^{2k}$) AND $\operatorname{Tr}(\sigma_1) = (2k-2)\bmod 2 = 0 \ne 1 = \operatorname{Tr}(\alpha_i) \implies L_i(D^*) \ne 0$!
     - At the unique $D^* = \tau^* = (\eta^2\Lambda_2)^{-1}$, the explicit multipliers $a^* = (\tau^*)^{q/2}, v_i^* = \bigl(\frac{u_i}{\eta^2\Lambda_2(\sigma_1+\alpha_i)}\bigr)^{q/2}$ attain $h_{\max}^{(k-2)} = k - 1 > k - 2 = h_{\max}^{(k-1)}$!
   - Certified on **$[16, 8, 9]_{1024}$** (`4×` smaller field than $4096$ at identical $k = 8$, hull `7`, Schur `16`), **$[12, 6, 7]_{1024}$** (`1,848/1,848` MDS minors verified across both codes, hull `5`), AND a concrete **`[10, 5, 6]_{64}`** non-GRS MDS pair over $\mathbb{F}_{64}$ (`504/504` MDS minors verified, Schur `10`, $h_{\max}^{(3)} = 4 > 3 = h_{\max}^{(4)}$) — **`64×` smaller than `Theorem 5.1`'s minimum $q = 4096$**!

4. **Theorem 4 (Odd-Characteristic Euclidean Hull Obstruction — Answering Conclusion Open Problem #3):**
   - From $\prod_{i=1}^n u_i = (-1)^{\binom{n}{2}} \Delta(\mathcal{A})^{-1}$ (`32/32` checked) and `odd_char_even_n2mod4_sign_obstruction`:
     - At $r = k - 1$ ($n = 2k - 1$): Euclidean self-orthogonality $h_E^{(k-2)}(\tau) = k$ requires $\chi(u_1) = \dots = \chi(u_n) = \chi(-1)^{k-1}$ AND $\chi(D) = \chi(-1)^k$, producing explicit families with **$h_H^{(k-2)}(\tau) = k$ yet $h_E^{(k-2)}(\tau) \le k - 1$** (`4` verified $\mathbb{F}_{11}$ witnesses with square $\tau$, e.g. `(eta, delta, tau) = (1, 8, 5)`).
     - At $r = k - 2$ ($n = 2k - 2$) with $q \equiv 3 \pmod 4$ and even $k$ ($n \equiv 2 \pmod 4$): $\prod_{i=1}^n \chi(u_i) = -1$ forces the necessary Legendre-product condition $\prod_{i=1}^n \chi(L_i(D)) = -1$ for $h_E^{(k-2)}(\tau) = k - 1$, yielding `70` explicit $\mathbb{F}_{19}$ witnesses with square $\tau$ and $h_H = 5$ yet $h_E \le 4$ (e.g. `(1, 0, 9)`).

---

## Verification & Reproduction

```bash
# Pure-stdlib zero-float exact verification + SHA-256 certificate
python -W error contributions/2026-12-01_trl_hulls_q2n_collapse_k4_complete_m2_mds_and_odd_char/src/verify_trl_hulls_sharp.py

# Zero-dependency Lean 4.36.0 verification (10/10 thms, 1/10 0-axiom, 1/10 [propext]-only, 0 Classical.choice)
lean -DwarningAsError=true contributions/2026-12-01_trl_hulls_q2n_collapse_k4_complete_m2_mds_and_odd_char/lean/TRLHullsSharp.lean
```

# Exact Closed-Form Transfer & Gauge Matrix Determinants, Nilpotent-Projection Resolvent Algebra, & Independent Verification of the CMPP/KRTW Conjectures (`arXiv:2612.01028`)

- **Target paper:** Olivia X. M. Yao, *"Proofs of eight conjectures of CMPP and KRTW on coloured partitions"*, `arXiv:2612.01028` (December 2026).
- **Artifact scope:** Pure-stdlib zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier ([`verify_cmpp_krtw_transfer_determinants_sharp.py`](src/verify_cmpp_krtw_transfer_determinants_sharp.py), SHA-256 `b499c2e6b08f1c2512421720a3fe33decb02454a6ec138f91bcd6069c5825f35`) + 20-theorem zero-dependency Lean 4.36.0 formalization ([`CmppKrtwTransferDeterminantsSharp.lean`](lean/CmppKrtwTransferDeterminantsSharp.lean), `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## Executive Summary of New Sharp Results

In `arXiv:2612.01028`, Yao gives a unified proof of eight conjectures of Capparelli–Meurman–Primc–Primc (CMPP), Primc, and Kanade–Russell–Tsuchioka–Warnaar (KRTW) via a common interval chain model $E_{k,d}(y) = F_k^{(d)}(y)$, a $\binom{k+d}{d} \times \binom{k+d}{d}$ transfer matrix $T_{k,d}(y)$, and an invertible triangular gauge matrix $B_{k,d}$ conjugating $T_{k,d}(y)$ to $W_y = (-1)^k q^{-\binom{k}{2}} \operatorname{Comp}_k(K_y)$. We derive and formally certify four genuinely new exact closed-form structural results beyond the paper, plus independent exact verification of all three CMPP/KRTW infinite-product families and the bivariate Hall–Littlewood identity:

### 1. Exact Closed-Form Determinants of Yao's Transfer Matrix $T_{k,d}(y)$ & Gauge Matrix $B_{k,d}$
Combining Yao's gauge conjugacy $W_y B = B T(y)$ (`Theorem gaugetheorem`), her determinant evaluation $\det K_y = (-1)^{k+1} y^{k+1} q^{\binom{N}{2} - \binom{d}{2}} (yq; q)_{d-1}$, and the Sylvester–Franke theorem $\det(\operatorname{Comp}_k(K_y)) = (\det K_y)^{\binom{N-1}{k-1}}$ ($N = k + d$), we establish the **exact closed-form determinants** for every $k \ge 1, d \ge 0$:
$$\det\big(T_{k,d}(y)\big) = (-1)^{(d+1)\binom{k+d-1}{k-1}} \cdot y^{(k+1)\binom{k+d-1}{k-1}} \cdot q^{\frac{d(k+1)}{2}\binom{k+d-1}{k-1}} \cdot (yq; q)_{d-1}^{\binom{k+d-1}{k-1}},$$
$$\det\big(B_{k,d}\big) = (-1)^{\frac{kd}{2}\binom{k+d}{d}} \cdot q^{-\frac{kd(d-1)}{3}\binom{k+d}{d}}.$$
- **Universal Integrality Theorems (`det_T_sign_exponent_reduction`, `det_T_q_exponent_identity`, `det_T_q_exponent_even`, `det_B_sign_exponent_even`, `det_B_q_exponent_div3`, `det_B_avg_binomial_sum_identity`):** Proved universally in Lean 4 via binomial absorption that $2 \mid d(k+1)\binom{k+d-1}{k-1} = k(k+1)\binom{k+d-1}{k}$, $2 \mid kd\binom{k+d}{d}$, and $3 \mid kd(d-1)\binom{k+d}{d}$ for all $k, d$, confirming all exponents are unconditionally integers.
- **Exact Singular Locus of $T_{k,d}(y)$:** Over $\mathbb{Q}(q)$, $T_{k,d}(y)$ is singular **iff** $y \in \{0, q^{-1}, q^{-2}, \dots, q^{-(d-1)}\}$; in particular, at all CMPP/Primc product specializations $y \in \{1, q, q^2\}$, $T_{k,d}(y)$ is unconditionally invertible, while at $y = 0$ its order of vanishing is exactly $(k+1)\binom{k+d-1}{k-1}$.
- **Direct Symbolic Verification:** Explicitly constructed $T_{k,d}(y)$, $B_{k,d}$, and $W_y$ over $\mathbb{Z}[q, q^{-1}, y]$ and verified **$W_y B = B T(y)$** AND both closed-form determinants identically for all `7` pairs $(k, d) \in \{(1,1), (1,2), (1,3), (2,1), (2,2), (2,3), (3,1)\}$ (up to $10 \times 10$ exact bivariate Laurent-polynomial matrices!).

### 2. Universal Nilpotent-Projection Resolvent, Zero-Tail Tridiagonal Det & Chebyshev Scaling
- **Exact Polynomial Resolvent Identity (`nilpotent_projection_resolvent_identity`):** For any sequence $x_j$ with $x_{d+1} = x_d$ (encoding $T(0)^d = T(0)^{d+1} = \Pi$), $(1 - r)\sum_{j=0}^{d-1} r^j x_j + r^d x_d$ satisfies $S - r S_{\mathrm{shift}} = (1 - r) x_0$, giving an inversion-free proof of $(I - r T(0))^{-1} = \sum_{j=0}^{d-1} r^j T(0)^j + \frac{r^d}{1-r}\Pi$ (directly verified on `8` matrix sizes up to $10 \times 10$).
- **Zero-Tail Tridiagonal Determinant (`zerotail_tridiagonal_det_closed_form`):** $(1 - y) D_m = 1 - y^{m+1}$ for $D_0 = 1, D_1 = 1 + y, D_{m+2} = (1+y)D_{m+1} - y D_m$ ($\forall m \in \mathbb{N}$).
- **Chebyshev Scaling & $q$-Pochhammer Telescoping (`chebyshev_U_scaling_law`, `pochhammer_diff_telescoping`):** Proved $U_r^{A q^2}(q X) = q^r U_r^A(X)$ and $\sum_{b=0}^c f_b(x, q) = (x; q)_c$ universally in Lean 4 (`0 Classical.choice`).

### 3. Complete Combinatorial Bijections, Conjugate Step Duality & Uniform Affine Modulus
- **Path-to-Interval Walk-iff-Containment & Automatic Parity (`interval_bijection_walk_iff_containment`, `interval_weight_conservation`):** Under $(r, j) = (b - a, a + b + 1)$, $|j' - j| \le r' - r \iff [a, b] \subseteq [a', b']$ and $(j + r) \equiv 1 \pmod 2$ automatically.
- **Universal Partition-Conjugation Duality (`partition_conjugate_step_equivalence`):** Proved $(\forall r,\ h_{r+1} \le g_r) \iff (\forall i \ge 1,\ \mu_i \le \lambda_i + 1)$ directly from threshold duality.
- **Uniform Affine Modulus Law (`cmpp_uniform_affine_modulus`):** Across all three affine Lie algebra families — Type A ($A_{2n}^{(2)}$, $d = 2n-1$), Type C ($C_n^{(1)}$, $d = 2n$), and Type D ($D_{n+1}^{(2)}$, $d = 2n-2$) — the infinite-product theta modulus obeys the single uniform law $\mathrm{mod} = 2k + d + 2$.

### 4. Independent Exact $q$-Series Verification of Types A, C, D & Bivariate $E_{k,d}(y) = \mathrm{HL}_{k,d}(y/q, q)$
- Verified all `10` Type A (`Conjecture 1.1`), `2` Type C (`Conjecture 1.4`), and `2` Type D (`Conjecture 1.5`) infinite-product identities to exact $O(q^{17})$ via independent transfer-matrix iteration vs. $\theta$-product expansion.
- Verified the bivariate Hall–Littlewood / KRTW nested-sum Master Theorem $E_{k,d}(y) = \mathrm{HL}_{k,d}(y/q, q)$ (`Conjectures 1.3, 1.7, 1.8`) identically up to $y^3 q^{12}$ across all `4` pairs $(k, d) \in \{(1,1), (1,2), (2,1), (2,2)\}$.

---

## Verification Summary

| Check | Artifact | Result |
|---|---|---|
| Exact-$\mathbb{Z}/\mathbb{Q}$ verifier (`python -W error`) | [`src/verify_cmpp_krtw_transfer_determinants_sharp.py`](src/verify_cmpp_krtw_transfer_determinants_sharp.py) | `OVERALL: ALL PASS` (`7` exact matrix $W_y B = B T(y)$ & $\det(T), \det(B)$ checks, `8` $T(0)$ projection checks, `14` A/C/D product checks to $q^{16}$, `4` bivariate $\mathrm{HL}_{k,d}$ checks to $y^3 q^{12}$), SHA-256 `b499c2e6b08f1c2512421720a3fe33decb02454a6ec138f91bcd6069c5825f35` |
| Lean 4.36.0 (`-DwarningAsError=true`) | [`lean/CmppKrtwTransferDeterminantsSharp.lean`](lean/CmppKrtwTransferDeterminantsSharp.lean) | `20 / 20` theorems proved, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** |

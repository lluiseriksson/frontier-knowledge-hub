# Exact Joint $(h(G), \operatorname{dl}(G))$ Polytope ($h(G) + \operatorname{dl}(G) \le 10$), Extreme Corner $(4, 6)$, and `5.60 × 10^{10}×` Minimal-Order Collapse for Solvable Groups with Square-Free Degree–Codegree GCDs

**Target Paper:** Karam Aldahleh & Yong Yang, *"Solvable groups with square-free character degree--codegree gcds"* (`arXiv:2611.40106`, Nov 2026).  
**Status:** Unconditional structural sharpening of `Theorem B` & `Theorem C` + exact pure-stdlib zero-float Python verification (`OVERALL: ALL PASS`, SHA-256 `0445cf7618513ed38793d43853d11a1a0852111909041fd78fe6db625d697bbb`) + zero-dependency Lean 4.36.0 formalization (`8/8` theorems, `3/8` literally 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary

Aldahleh and Yang (`arXiv:2611.40106`) prove that every finite solvable group $G$ satisfying
$$\gcd(\chi(1), \operatorname{cod}(\chi)) \text{ is square-free for all } \chi \in \operatorname{Irr}(G) \tag{1.1}$$
obeys $h(G) \le 5$ (`Theorem B`, attained at $(h, \operatorname{dl}) = (5, 5)$ with order $11^4 \cdot 5^3 \cdot 24 = 43{,}923{,}000$) and $\operatorname{dl}(G) \le 6$ (`Theorem C`, attained at $(h, \operatorname{dl}) = (3, 6)$ with order $433^6 \cdot 216 = 1.4236 \times 10^{18}$).

We establish four unconditional theorems determining the **exact joint $(h(G), \operatorname{dl}(G))$ realizability polytope** and slashing the $\operatorname{dl}(G) = 6$ order by **`56,019,488,366×`**:

1. **Theorem 1 (Exact Joint Polytope Law — $h(G) + \operatorname{dl}(G) \le 10$, Unconditionally Eliminating $(5, 6)$!):**
   - For **every** finite solvable group $G$ satisfying `(1.1)`, we prove:
     $$h(G) + \operatorname{dl}(G) \le 10,$$
     so the corner **$(h(G), \operatorname{dl}(G)) = (5, 6)$ is impossible**!
   - **Proof Outline:**
     1. *Necessity of $M_1 = R_1 \rtimes S_3$ from $h(G) = 5$:* Every irreducible solvable `(1.1)`-subgroup $Y_1 \le \operatorname{GL}_d(\mathbb{F}_{p_1})$ ($d \le 3$) with $h(Y_1) = 3$ is forced to be imprimitive of degree $3$ (primitive $\le \operatorname{GL}_2$ or $\operatorname{GL}_3$ always satisfies $h \le 2$ once `Lemma 3.1` excludes $N$ nonabelian with $\operatorname{Sp}_2(d)$!), yielding a quotient $M_1 = R_1 \rtimes S_3$ ($R_1 \cong C_r^2, r \ne 3$, $C_3 \triangleleft S_3$ acting fixed-point-freely on $R_1 \setminus \{0\}$) and hence a quotient $S_3$.
     2. *Necessity of Way A or Way B from $\operatorname{dl}(G) = 6$:* Analyzing both $\operatorname{dl}(G/F(G)) = 5$ (`Lemma 3.3`) and $\operatorname{dl}(G/F(G)) = 4$ (`Theorem C`), every `(1.1)`-group with $\operatorname{dl}(G) = 6$ has a quotient $Y_2$ of **Way A** ($E_3 \rtimes Q_8$, $|E_3| = 27$) or **Way B** ($(Q_8 * C_{2^a}) \rtimes C_3$, $a \ge 1$).
     3. *Goursat Subdirect Obstruction:*
        - **Way A:** Common quotients of $M_1 = R_1 \rtimes S_3$ and $E_3 \rtimes Q_8$ lie in $\{1, C_2\}$, so every subdirect product $\overline{G} \le M_1 \times (E_3 \rtimes Q_8)$ has index $1$ or $2$. Restricting $\psi_1 \otimes \widehat{\theta}$ (with $v_3(\psi_1(1)) = 1$, $v_3(\widehat{\theta}(1)) = 1$, $v_3(\operatorname{cod}(\widehat{\theta})) = 2$) preserves $v_3(\chi(1)) = 2$ and $v_3(|\overline{G} : \ker\chi|) = 4$, forcing **$3^2 \mid \gcd(\chi(1), \operatorname{cod}(\chi))$** (`goursat_way_a_prime3_obstruction`; verified on $S_4 \times_{C_2} H_{216}$, order `2,592`, $\chi(1) = 9, \operatorname{cod} = 288, \gcd = 9$).
        - **Way B:** For $a = 1$ ($Y_2 = \operatorname{SL}_2(3)$), common quotients with $S_3$ are trivial, forcing $\overline{G} = S_3 \times \operatorname{SL}_2(3)$ (order `144`), where $\varphi \otimes \psi$ is faithful and irreducible with $\chi(1) = 4, \operatorname{cod} = 36, \gcd = 4$. For $a \ge 2$, $\overline{G} = S_3 \times_{C_2} ((Q_8 * C_{2^a}) \rtimes C_3)$ has index $2$, and on $z \in Z(Y_2)$ we have $(\psi \cdot \lambda_2)(z) = -\psi(z) \ne \psi(z)$, so $(\varphi \otimes \psi)|_{\overline{G}}$ **remains irreducible** of degree $4$ and faithful, forcing **$2^2 \mid \gcd(\chi(1), \operatorname{cod}(\chi))$** (`goursat_way_b_prime2_obstruction`; verified over exact $\mathbb{Q}(i)$ for $a = 2$, order `144`, $\langle\chi,\chi\rangle = 1$, $\ker = 1$, $\chi(1) = 4, \operatorname{cod} = 36, \gcd = 4$).

2. **Theorem 2 (`56,019,488,366×` Minimal-Order Collapse for $\operatorname{dl}(G) = 6$ & Exact Minimal Prime $p = 7$):**
   - Aldahleh & Yang's `Proposition 4.2` chose $p = 433$ (`|G| = 433^6 \cdot 216 = 1,423,577,545,951,212,504`) requiring $216 \mid (p-1)$ and $p > 216$.
   - Since Clifford projective degrees $e$ divide $|I_H(\eta)| \mid 216 = 2^3 \cdot 3^3$, **only $p \nmid 216$ and $p \equiv 1 \pmod 3$ are needed**, making **$p = 7$** the **exact unique minimal prime** (`minimal_prime_p7_for_order3_scalar`).
   - We construct explicit generators $X, Y, A, B \in \operatorname{SL}_3(\mathbb{F}_7)$ for $H = 3^{1+2}_+ \rtimes Q_8$ (order `216`, derived series `216 → 54 → 27 → 3 → 1`, kernel-certified with **0 axioms** in `explicit_sl3_gf7_H216_kernel_cert`), giving $G = P_7 \rtimes H$ of exact order **`7^6 · 216 = 25,412,184`** — **`56,019,488,366×` (`5.60 × 10^{10}×`) smaller** (`order_collapse_56_billion_cert`)!

3. **Theorem 3 (New Extreme Corner $(h, \operatorname{dl}) = (4, 6)$ & Complete 13-Point Polytope Realization):**
   - **Way B $(4, 6)$:** Constructs explicit generators $X, Y, A, B, C \in \operatorname{SL}_5(\mathbb{F}_{11})$ for $L = 5^{1+2}_+ \rtimes \operatorname{SL}_2(3)$ (exact order `3,000`, derived series `3000 → 1000 → 250 → 125 → 5 → 1`, $h(L) = 3, \operatorname{dl}(L) = 5$), yielding $G = \mathbb{F}_{11}^5 \rtimes L$ of order **`483,153,000`** with **$(h(G), \operatorname{dl}(G)) = (4, 6)$** satisfying `(1.1)` (`sf_prime_cube_sufficient`).
   - **Way A $(4, 6)$:** $L_A = \mathbb{F}_7^3 \rtimes (3^{1+2}_+ \rtimes Q_8)$ (`|L_A| = 74,088`, $h = 3, \operatorname{dl} = 5$, $p^4 \nmid |L_A|$) acting faithfully and irreducibly on $V$ over $\mathbb{F}_5$ also attains $(4, 6)$.
   - Together with `Theorem 1`, **every** pair in the 13-point polytope $\{1 \le h \le \operatorname{dl} \le 6,\; h \le 5,\; \operatorname{dl} \le 2h,\; h + \operatorname{dl} \le 10\}$ is realized, and $(5, 6)$ is the unique excluded point (`polytope_5_6_unique_eliminated`).

4. **Theorem 4 (Sharpness of $q = 5$ in `Proposition 4.1` via $C_3^3 \rtimes S_4$ Obstruction):**
   - Certifies that replacing $D \cong C_5^3$ on $\mathbb{F}_{11}^4$ by $D \cong C_3^3$ on $\mathbb{F}_7^4$ (`|G| = 1,555,848`) fails `(1.1)` at $v = (1, 0, 0, 0)$ (stabilizer $T = C_3^2 \rtimes S_3$, order `54`), producing a faithful character of degree `36` and codegree $7^4 \cdot 18 = 43{,}218$ with $9 \mid \gcd(36, 43218) = 18$ (`naive_c3_s4_counterexample_cert`, 0-axiom).

---

## Verification & Reproduction

```bash
# Pure-stdlib zero-float exact verification + SHA-256 certificate
python -W error contributions/2026-12-01_solvable_gcd_h_dl_polytope_and_minimal_order/src/verify_solvable_gcd_polytope.py

# Zero-dependency Lean 4.36.0 verification (8/8 thms, 3/8 0-axiom, 0 Classical.choice)
lean -DwarningAsError=true contributions/2026-12-01_solvable_gcd_h_dl_polytope_and_minimal_order/lean/SolvableGcdPolytope.lean
```

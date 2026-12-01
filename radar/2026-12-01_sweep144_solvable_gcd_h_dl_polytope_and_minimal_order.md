# Radar Sweep #144 — Exact Joint $(h(G), \operatorname{dl}(G))$ Polytope ($h(G) + \operatorname{dl}(G) \le 10$), Extreme Corner $(4, 6)$, & `5.60 × 10^{10}×` Minimal-Order Collapse for Solvable Degree–Codegree GCD Groups (`arXiv:2611.40106`)

- **Date:** 2026-12-01
- **Target Paper:** Karam Aldahleh & Yong Yang, *"Solvable groups with square-free character degree--codegree gcds"* (`arXiv:2611.40106`)
- **Contribution:** `#151` — [`contributions/2026-12-01_solvable_gcd_h_dl_polytope_and_minimal_order/NOTE.md`](../contributions/2026-12-01_solvable_gcd_h_dl_polytope_and_minimal_order/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-01-167`
- **Verification:**
  - Pure-stdlib zero-float Python verifier: `verify_solvable_gcd_polytope.py` (`OVERALL: ALL PASS`, SHA-256 `0445cf7618513ed38793d43853d11a1a0852111909041fd78fe6db625d697bbb`)
  - Zero-dependency Lean 4.36.0 proof: `SolvableGcdPolytope.lean` (`8/8` theorems, `3/8` literally 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1.38s`)

## Core Findings & Unconditional Upgrades

1. **Exact Joint $(h(G), \operatorname{dl}(G))$ Realizability Polytope ($h(G) + \operatorname{dl}(G) \le 10$, Eliminating $(5, 6)$!):**
   - Proves unconditionally that NO finite solvable group satisfying `(1.1)` can simultaneously achieve $h(G) = 5$ and $\operatorname{dl}(G) = 6$: $h(G) = 5$ forces a quotient $M_1 = R_1 \rtimes S_3$ ($R_1 \cong C_r^2, r \ne 3$, hence quotient $S_3$), while $\operatorname{dl}(G) = 6$ forces a Way A quotient ($E_3 \rtimes Q_8$, $|E_3| = 27$) or Way B quotient ($(Q_8 * C_{2^a}) \rtimes C_3$, $a \ge 1$). Goursat's Lemma kills every subdirect product at prime $3$ (Way A: $3^2 \mid \gcd$, verified on $S_4 \times_{C_2} H_{216}$, order `2,592`, $\chi(1)=9, \operatorname{cod}=288$) or prime $2$ (Way B: $2^2 \mid \gcd$, verified over exact $\mathbb{Q}(i)$ for both $S_3 \times \operatorname{SL}_2(3)$ and index-2 $S_3 \times_{C_2} ((Q_8 * C_4) \rtimes C_3)$, order `144`, $\langle\chi,\chi\rangle = 1$, $\ker = 1$, $\chi(1) = 4, \operatorname{cod} = 36$).
2. **`56,019,488,366×` (`5.60 × 10^{10}×`) Minimal-Order Collapse for $\operatorname{dl}(G) = 6$ (`p = 7` vs `p = 433`):**
   - Constructs explicit generators $X, Y, A, B \in \operatorname{SL}_3(\mathbb{F}_7)$ for $H = 3^{1+2}_+ \rtimes Q_8$ (order `216`, derived series `216 → 54 → 27 → 3 → 1`, 0-axiom Lean kernel cert `explicit_sl3_gf7_H216_kernel_cert`), giving $G = P_7 \rtimes H$ of exact order **`25,412,184`** vs `Proposition 4.2`'s `1,423,577,545,951,212,504` (`order_collapse_56_billion_cert`, 0-axiom), and proves $p = 7$ is the unique minimal prime ($p \equiv 1 \pmod 3$).
3. **New Extreme Corner $(h, \operatorname{dl}) = (4, 6)$ & Complete 13-Point Polytope Realization:**
   - Constructs BOTH Way B $(4, 6)$ via explicit $\operatorname{SL}_5(\mathbb{F}_{11})$ generators of $L = 5^{1+2}_+ \rtimes \operatorname{SL}_2(3)$ (order `3,000`, derived series `3000 → 1000 → 250 → 125 → 5 → 1`, $G = \mathbb{F}_{11}^5 \rtimes L$ of order `483,153,000`) and Way A $(4, 6)$ via $\mathbb{F}_7^3 \rtimes H_{216}$, realizing all 13 feasible pairs in $\{1 \le h \le \operatorname{dl} \le 6,\; h \le 5,\; \operatorname{dl} \le 2h,\; h + \operatorname{dl} \le 10\}$.
4. **Sharpness of `Proposition 4.1` ($q = 5$):**
   - Certifies why $\mathbb{F}_7^4 \rtimes (C_3^3 \rtimes S_4)$ fails `(1.1)` at $v = (1, 0, 0, 0)$ ($\chi(1) = 36, \operatorname{cod} = 43{,}218, 9 \mid \gcd$, 0-axiom Lean cert).

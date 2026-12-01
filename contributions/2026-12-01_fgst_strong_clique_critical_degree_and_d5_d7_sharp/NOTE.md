# Parallel-Multiplicity Ceiling, Zero-Supplement $D = 5$ Refutation, Critical-Degree $D = 7$ Dichotomy, and Linear-Dual $|W| \le 15$ Tightening for the Faudree–Gyárfás–Schelp–Tuza Conjecture

**Target Paper:** Zhijun Lu, Chengshuo Qiao, Qirui Ying & Huimin Song (Shandong University), *"The Proof of the Faudree–Gyárfás–Schelp–Tuza Conjecture"* (`arXiv:2611.38638`).  
**Status:** Unconditional mathematical sharpenings + exact pure-stdlib zero-float Python verification (`OVERALL: ALL PASS`, SHA-256 `6f6daf647bf34c34525bfe79ffbd21552d56663d8c40c44c382baebba628fda5`) + zero-dependency Lean 4.36.0 formalization (`10/10` theorems, `1/10` literally 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2.67s`).

---

## Executive Summary

Lu, Qiao, Ying & Song (`arXiv:2611.38638`) settle the 1990 Faudree–Gyárfás–Schelp–Tuza (FGST) conjecture $\omega(L(G)^2) \le f(\Delta) := \Delta^2 + \lfloor \Delta/2 \rfloor^2$ for all finite loopless multigraphs via weighted flag algebras (for even $\Delta$ and odd $\Delta \ge 9$), an external-supplement DP for $\Delta = 5$, and a $22{,}217{,}393$-clause SAT refutation across $51$ arrangements with $|W| \le 16$ for $\Delta = 7$.

We establish four unconditional sharpenings, algebraic classifications, and zero-supplement certificates:

1. **Theorem 1 (Universal Sharp Parallel-Multiplicity Ceiling & One-Line Parallel-Free Elimination at $D \in \{3, 4\}$):**
   - From `eq:odd-degree-root-count` ($m \le 2D - k + (D-1)q \le 2D^2 - (2D-1)k$), every hypothetical FGST counterexample ($m \ge f(D) + 1$) containing a parallel marked pair of multiplicity $k \ge 2$ satisfies
     $$(2D - 1)k \le D^2 - \lfloor D/2 \rfloor^2 - 1 \implies k \le \left\lfloor \frac{3D + 3}{8} \right\rfloor \qquad (\forall D \ge 1),$$
     which is **sharp at $D = 7$** ($k = 3$).
   - Immediately (`parallel_free_d3_d4`), at **$D = 3$ and $D = 4$**, we have $k \le 1$ — **no counterexample with $m \ge f(D) + 1$ can contain any parallel marked edge ($b = 0$)**! At $D = 4$, combining this with the elementary simple-graph bound $s \le 20$ (`Theorem 2.6`) resolves all $D = 4$ multigraphs in one line without weighted flag densities (`Theorem 2.5`). At $D \in \{5, 6\}$, $k = 2$ uniquely.

2. **Theorem 2 (Complete Zero-Supplement Standalone Refutation of $D = 5$ Parallel Marked Pairs):**
   - Lu–Qiao–Ying–Song (`Section 4.3`, lines 2058–2119) delegate the 21 arrangements on $A \cup \{u, v\}$ (`Figure S4.21`) and the DP verification (`Appendix SF.1`) to an external supplement.
   - We independently enumerate all $S_3 \times S_3 \rtimes \mathbb{Z}_2$ isomorphism classes satisfying $p + i_m + 2 i_u \le 2$, certifying **exactly 21 arrangements** (`19` with simple marked edges inside $A$, `2` with a parallel marked pair of multiplicity $2$ inside $A$), and run the exact integer dynamic program $V(c)$ on all 21 arrangements with zero external dependencies, proving $\max_{1 \le j \le 21} (\mathrm{fixed}_j + V(c_j)) = \mathbf{27} < 30 = f(5) + 1$ (exact distribution: `16:1, 17:2, 18:3, 20:1, 21:2, 22:3, 24:2, 25:3, 26:3, 27:1`).

3. **Theorem 3 (Exact Critical-Degree $D = 7$ Dichotomy & Linear-Dual $|W| \le 15$ Tightening on `14/51` SAT Arrangements):**
   - Generalizing `Section 4.3`'s joining-edge quadratic count to arbitrary maximum degree $D \ge 3$ gives
     $$w^2 + \Phi(G_A, n) \le (3D - 2)w - D_A, \qquad \Phi(G_A, n) := \sum_{a \in A} n_a^2 + 2\sum_{ab \in E(G_A)} (n_a + n_b - n_a n_b) \ge \sum_{a \in A} \bigl[n_a^2 + d_{G_A}(a)\,n_a(2 - n_a)\bigr],$$
     where substituting $d_{G_A}(a) \le (D - 1) - n_a$ yields the universal cubic
     $$P_D(n) := n\bigl(n^2 - D n + 2(D - 1)\bigr).$$
   - **Exact Critical-Degree Dichotomy (`critical_cubic_nonneg_le7` & `critical_cubic_neg_ge8`):**
     - $P_D(n) \ge 0$ for **all $n \in \mathbb{N}$** if and only if **$D \le 7$** (at $D = 7$, $P_7(n) = n(n - 3)(n - 4)$ hits zero precisely at the integer roots $n \in \{0, 3, 4\}$).
     - For **every $D \ge 8$**, $P_D(\lfloor D/2 \rfloor) < 0$ (starting at $D = 8, n = 4$: $P_8(4) = -8 < 0$), proving that **$D = 7$ is literally the exact algebraic boundary** of the quadratic $W$-bounding method.
   - **Universal Linear-Dual Certificate at $D = 7$ (`d7_phi_linear_dual_and_w15` & `d7_q9_p3_w_le_15`):**
     - For **every** $0 \le n \le 6$ and $0 \le d \le 6 - n$, we prove the pointwise linear-dual inequality
       $$\bigl[n^2 + d n (2 - n)\bigr] + 2 d \ge n \qquad (\text{exact equality at } n = 4, d = 2).$$
     - Summing over $a \in A$ yields the closed-form lower bound **$\Phi(G_A, n) \ge w - 4 e_A$**, upgrading $w^2 \le 19w - D_A$ to
       $$w^2 \le 18 w - (D_A - 4 e_A)!$$
     - Consequences at $D = 7$:
       1. For all $q = 9$, $D_A \ge 41$ immediately eliminates $w \ge 17$ in one line ($19w < w^2 + 41$, `d7_q9_w_le_16_direct`), avoiding the $\{3,3,3,4,4\}$ partition argument.
       2. For **all 14 of the 51 SAT arrangements** with $(q = 9, p = 3)$, coupling $i_m + 2 i_u + U \le 3$, $e_A \le i_m + i_u$, and $D_A \ge 50 - i_m + U$ yields $D_A - 4 e_A \ge 35$, which contradicts $w = 16$ ($16^2 = 256 > 253 = 18 \cdot 16 - 35$) — **unconditionally tightening $|W| \le 16 \to |W| \le 15$ on 14/51 arrangements**!

4. **Theorem 4 (Exact Verification & Zero-Choice Formalization of Odd-$D$ Rational Thresholds & `Table 2`):**
   - Verifies in exact zero-float `Fraction` arithmetic and formalizes in Lean 4.36.0: exact $C_5$ blow-up identities (`fgst_blowup_even_odd`), exact monotonicity of $M(D) = \frac{5D^2 - 2D + 5}{4D^2}$ for odd $D \ge 5$, exact `Section 4.1` thresholds $M(D) \ge \frac{98}{81}$ ($D \ge 9$) and $M(D) \ge \frac{11}{9}$ ($D \ge 15$) (`odd_D_c5_and_s_thresholds`), exact $D \in \{11, 13\}$ $b > 0$ and $M(59) = \frac{4323}{3481} > \frac{4967}{4000}$ certificates (`d11_d13_b_pos_and_m59_cert`, 0-axiom!), and all 11 rows of `Table 2` (`Lemma S3.12` $e_+$-bounds).

---

## Verification & Reproduction

```bash
# Pure-stdlib zero-float exact verification + standalone D=5 DP + SHA-256 certificate
python -W error contributions/2026-12-01_fgst_strong_clique_critical_degree_and_d5_d7_sharp/src/verify_fgst_strong_clique_sharp.py

# Zero-dependency Lean 4.36.0 verification (10/10 thms, 1/10 0-axiom, 0 Classical.choice)
lean -DwarningAsError=true contributions/2026-12-01_fgst_strong_clique_critical_degree_and_d5_d7_sharp/lean/FgstStrongCliqueSharp.lean
```

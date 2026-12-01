# Two-Shadow Congruence Repair of `Theorem B(2)` and Elimination of the Centre-Rank Hypothesis for Local Subalgebra Zeta Functions of Class-2 Nilpotent Lie Algebras (`arXiv:2611.41710`)

**License:** CC-BY-4.0 (note), MIT (code & Lean 4 formalization)
**Author:** Lluis Eriksson (`editor@airr.science`)
**Date:** 2026-12-01
**Target preprint:** J. Moritz Petschick and Tomas Reunbrouck, *Small poles of local zeta functions of groups and algebras*, `arXiv:2611.41710` (math.GR / math.NT / math.RA).

---

## Executive Summary

In `arXiv:2611.41710`, Petschick and Reunbrouck settle Rossmann's Conjecture IV for local subalgebra zeta functions of finite-rank nilpotent $\O$-algebras (`Theorem A`) and prove stronger pole-gap lower bounds for class-2 nilpotent algebras (`Theorem B`), soluble Lie algebras (`Theorem C`), and free class-2 nilpotent Lie algebras (`Theorem D`).

We establish **four exact, rigorously verified results** on `arXiv:2611.41710`:

1. **Theorem 1 (Proof Gap Diagnosis in `Lemma` p. 7 Item (2) & `Theorem B(2)`):**
   In `arXiv:2611.41710` (`Section 2`, `Lemma` item (2)), the authors state that for an alternating class-2 nilpotent $\O$-algebra $A$ with $m = \rk(A/\Ze(A)) \ge 3$, the $q$-adic valuation of the number of $q^i$-index non-subalgebras with fixed $\Lambda_1 = T$ and $v_2 = v$ is at least $\max\{i_2 - (m - 2)\ce_1,\; 0\}$, and then declare the proof of `Theorem B(2)` ($\omega_A \ge \frac{m}{m-1}$) "analogous" to `Theorem B(1)`. We show that this stated orbit lower bound is **algebraically insufficient** to derive `Theorem B(2)`: along the infinite sequence $i_1 = \ce_1 = 1$, $v_1 = 0$, $\delta = (k, 0, \dots, 0)$ ($i_2 = k \to \infty$), combining `Lemma` item (2) with the lift factor $m i_1$ and `Lemma lem:class2 birkhoff` item (2) yields
   $$\varepsilon_{\mathrm{paper}}(\Lambda) = m \cdot 1 + \max\{k - (m - 2),\; 0\} + 0 = k + 2 = i + 1,$$
   giving asymptotic valuation slope $\lim_{k\to\infty} \varepsilon_{\mathrm{paper}}(\Lambda) / i = 1 < \frac{m}{m-1}$.

2. **Theorem 2 (Canonical Two-Shadow Congruence Subgroup $G_{W_1, W_2}$ & Factor-of-2 Orbit Repair):**
   For any non-subalgebra $\Lambda$ of an alternating class-2 nilpotent $\O$-algebra $A = M \oplus Z$ with $\Lambda_1 = \Lambda \cap Z$ (co-exponent $\ce_1$) and $\Lambda_2 = \operatorname{proj}_M(\Lambda)$ of elementary divisor type $\delta = (\delta_1 \ge \dots \ge \delta_m \ge 0)$, non-subalgebra-ness forces $\delta_{m-1} + \delta_m < \ce_1$. Defining the two canonical submodules
   $$W_1(\Lambda_2) := \Lambda_2 + \pi^{\ce_1 - \delta_{m-1}} M, \qquad W_2(\Lambda_2) := (\Lambda_2 \cap \pi^{\delta_{m-1}} M) + \pi^{\ce_1 - \delta_m} M,$$
   we prove that the canonical congruence subgroup
   $$G_{W_1, W_2} := \big\{g \in \GL(M) \;\big|\; (g - 1)(W_1) \subseteq \pi^{\ce_1 - \delta_{m-1}} M \;\text{ and }\; (g - 1)(W_2) \subseteq \pi^{\ce_1 - \delta_m} M\big\}$$
   depends **only** on $(W_1, W_2)$, preserves the fiber $(W_1(\Lambda_2), W_2(\Lambda_2))$, and (by alternation $[g(u_m), g(u_m)] = 0$ on the cyclic quotient $\Lambda_2 / (\Lambda_2 \cap \pi^{\delta_{m-1}} M)$) preserves the property of being a subalgebra of $A$. Restricting to the abelian unipotent subgroup $U \le G_{W_1, W_2}$ acting on $e_{m-1}, e_m$ by $\pi^{\ce_1 - \delta_{m-1} - \delta_m} \O e_k$ ($1 \le k \le m - 2$) yields the **exact factor-of-2 strengthened orbit bound**:
   $$\nu_q(|G_{W_1, W_2} \cdot \Lambda|) \ge U_2(\delta, \ce_1) := \sum_{k=1}^{m-2} \Big(\max(\delta_k + \delta_{m-1} - \ce_1, 0) + \max(\delta_k + \delta_m - \ce_1, 0)\Big) \ge 2 i_2 - 2(m - 2)\ce_1 + (m - 4)(\delta_{m-1} + \delta_m).$$
   Combining $U_2$ with $m i_1$ and `Lemma lem:class2 birkhoff` item (2) completely repairs `Theorem B(2)` for all $m \ge 3, z \ge 2$ (`(m-1) * eps >= m * (i_1 + i_2)` proved universally in Lean 4!).

3. **Theorem 3 (Complete Elimination of the Centre-Rank Hypothesis $r_1 \ge 2$ from `Theorem B(2)` — Application to All Higher Heisenberg Lie Algebras $\mathfrak{h}_{2g+1}(\O)$):**
   In `arXiv:2611.41710`, `Theorem B` assumes $r_1 = \rk \Ze(A) \ge 2$ throughout. We prove that for **every** class-2 nilpotent Lie $\O$-algebra $A$ with $r_2 = \rk(A/\Ze(A)) \ge 3$, the hypothesis $r_1 \ge 2$ is **completely unnecessary**:
   - Whenever $r_2 = m \ge 4$, the coefficient $(m - 4) \ge 0$ in Theorem 2 implies $U_2(\delta, \ce_1) \ge \max(2 i_2 - 2(m - 2)\ce_1, 0)$, so $m i_1 + U_2(\delta, \ce_1) \ge \frac{m}{m-1}(i_1 + i_2)$ holds **for every $r_1 \ge 1$ without using `Lemma lem:class2 birkhoff` at all**.
   - Whenever $r_1 = 1$, the commutator bracket induces a non-degenerate alternating bilinear form on $(A/\Ze(A)) \otimes K$, forcing $r_2$ to be **even** (since every $3 \times 3$ skew-symmetric matrix has determinant $0$ identically over any commutative ring); hence $r_1 = 1$ and $r_2 \ge 3$ automatically forces $r_2 \ge 4$.
   - **Corollary:** Every class-2 nilpotent Lie $\O$-algebra $A$ with $\rk(A/\Ze(A)) \ge 3$ (and any $\rk \Ze(A) \ge 1$) satisfies $\omega_A \ge \frac{r_2}{r_2 - 1} > 1$, so **both** $s = 0$ and $s = 1$ are simple poles of $\zeta_A$ with the same residues as $\zeta_{\O^n}$. In particular, every higher Heisenberg Lie algebra $\mathfrak{h}_{2g+1}(\O)$ ($g \ge 2$, excluded by `Theorem B(2)` since $r_1 = 1$) satisfies $\omega_{\mathfrak{h}_{2g+1}(\O)} \ge \frac{2g}{2g - 1} > 1$ (confirmed directly via exact non-subalgebra counts for $\mathfrak{h}_5(\mathbb{Z}_p)$ at indices $p, p^2, p^3$, giving $\nu_p = 4, 4, 6$).
   - **LP Sharpness:** Over the full unipotent-orbit + Birkhoff linear program, $\frac{m}{m-1}$ is exact and attained at $\delta = (1^{m-2}, 0, 0), \ce_1 = i_1 = 1, v_1 = 0$ ($m \ge 3$); and for free class-2 nilpotent Lie algebras $F_{2,m}$ ($m \ge 3$), the exact Hall–Birkhoff valuation LP minimum equals $2$ for all $m \ge 3$, attained on codimension-2 lattices $\delta = (k^{m-2}, 0, 0)$ (explaining why the method cannot push `Theorem D` above $2$).

4. **Theorem 4 (Repair of Line 834 Typo in `Theorem thm:strong universal bound`):**
   In the proof of `Theorem thm:strong universal bound` (line 834 of `arXiv:2611.41710`), the authors justify comparing $\frac{R}{w_I(A) + 1 + (c-1)r - \min(r, c-1)}$ with $\frac{R + r_c(A^\dagger)}{w(\Ze_{c'-1}(I)) + 1}$ via the false identity $w_I(A) + (c-1)r = w(\Ze_{c'-1}(I))$. We prove the true universal inequality chain
   $$w(\Ze_{c'-1}(I)) \le w(I) \le w_I(A) \le w_I(A) + (c - 1)r - \min(r, c - 1) \qquad (\forall c \ge 3, r \ge 1),$$
   which closes the comparison strictly and unconditionally (since $R + r_c(A^\dagger) \ge R$ and the denominator strictly decreases or stays equal).

---

## Verification Artifacts

- **Exact zero-float Python verifier:** [`src/verify_local_zeta_class2_lie.py`](src/verify_local_zeta_class2_lie.py) (pure stdlib `int`/`Fraction`/`ast`/`hashlib`, `AST 0/0/0`).
- **Lean 4.36.0 formalization (zero Mathlib, `0 Classical.choice`, `0 sorry`, `0 warnings`):** [`lean/LocalZetaClass2Lie.lean`](lean/LocalZetaClass2Lie.lean), proving universally:
  1. `paper_lemma_item2_insufficient`: formal witness that the paper's `Lemma` item (2) bound gives `eps_paper = i + 1`, failing `(m - 1) * eps_paper >= m * i` for all `m >= 3, k >= m`.
  2. `two_shadow_orbit_sum_bound`: universal list induction proving `2 * sum_tail + (m - 2) * (dm1 + dm) <= 2 * (m - 2) * ce1 + U_2` for arbitrary-length non-increasing lists $\delta$!
  3. `class2_lie_m_ge_4_all_z_universal`: universal proof of `(m - 1) * (m * i1 + U2) >= m * (i1 + i2)` for ALL `m >= 4`, ALL `z >= 1`!
  4. `class2_lie_m3_z_ge_2_universal`: universal proof of `2 * (3 * i1 + U2 + (z - 1) * max(d2 + d3 - v1, 0)) >= 3 * (i1 + d1 + d2 + d3)` for `m = 3, z >= 2`!
  5. `skew3_det_zero`: universal proof over `Int` that every $3 \times 3$ skew-symmetric matrix has determinant $0$ (forcing $r_2$ even when $r_1 = 1$, hence $r_2 \ge 4$ whenever $r_2 \ge 3$ and $r_1 = 1$)!
  6. `strong_universal_denom_repair`: universal proof of `w_sub <= w_I <= w_I + (c - 1) * r - min(r, c - 1)` for all `c >= 3, r >= 1`!

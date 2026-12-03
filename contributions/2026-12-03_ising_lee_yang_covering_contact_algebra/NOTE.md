# Contact-Coefficient Structure Theorem, Two-Sheeted Replica/Pinned-Fibre Algebra & Exact Section 12 Audit of `arXiv:2612.02542`

- **Target Paper:** Yusuke Watanabe, *A Covering Conjecture for the First Lee--Yang Zero of the Ferromagnetic Ising Model*, `arXiv:2612.02542` (`math.CO`, Dec 2026).
- **Contributions:**
  1. **New Contact-Coefficient Structure Theorem (sharpening Lemma 5.1 & Section 5.1):** Proved exact $2^{p-1}$ divisibility, edge monotonicity, extremal Euler-zigzag bounds, and cycle/complete-graph closed forms for Watanabe's contact coefficient $\mathcal{K}(Q)$, audited exhaustively on all `33,867` labelled simple graphs on $p \le 6$ vertices and formalized in Lean 4.36.0.
  2. **New Two-Sheeted Pinned-Fibre Identity $(\star)$ & Exact Replica Algebra (extending Theorem A / Section 4):** Derived the exact pinned-fibre expansion $P_{G,v}^2 = P_{H,S} + \sum_{\mathcal{U}\ne\varnothing, v\notin\bigcup\mathcal{U}}(\prod D_\epsilon(U)) P_{H_{V\setminus\bigcup\mathcal{U}}, S}$ as a limiting specialization of Theorem 4.2, identifying the exact disconnected-subcover mechanism obstructing a naive proof of Conjecture 11.1 (`conj:stronger-phase`) for two-sheeted covers.
  3. **Complete Zero-Float Exact Rational Audit of ALL Section 12 Failed-Strengthening Counterexamples + Parity Lemma (`Lemma 5.2`):** Independently derived and certified all five counterexamples in pure rational arithmetic (including extending Example 12.4's `(LT-0)` check `20` orders deeper to $w^{50}$ and certifying all `18/18` switches in Example 12.5 via exact Sturm sequences).

---

## 1. Contact-Coefficient Structure Theorem (Sharpening Section 5.1)

For any simple graph $Q$ on $[p]$ ($p \ge 1$), Watanabe's contact coefficient
$$\mathcal{K}(Q) = (-1)^{p-1} \sum_{\substack{A \subseteq E(Q) \\ ([p], A)\text{ connected}}} (-2)^{|A|}$$
satisfies the deletion–XOR-contraction recurrence $\mathcal{K}(Q) = \mathcal{K}(Q - ij) + 2\,\mathcal{K}(Q / ij)$ (`Lemma 5.1`), where parallel edges formed during contraction cancel via $(1 - 2)^2 - 1 = 0$. From this recurrence and the exponential formula for $Z_{\text{all}}(p) = (-1)^{\binom{p}{2}}$, we establish:

1. **Universal $2^{p-1}$ Divisibility (`contact_divisible_by_pow2`):** $2^{p-1} \mid \mathcal{K}(Q)$ for EVERY simple graph $Q$ on $p \ge 1$ vertices.
2. **Edge Monotonicity & Extremal Euler-Zigzag Sandwich (`contact_edge_monotone`, `contact_complete_euler_table`):** For every connected simple graph $Q$ on $p \ge 1$ vertices,
   $$2^{p-1} = \mathcal{K}(T_p) \le \mathcal{K}(Q) \le \mathcal{K}(K_p) = 2^{p-1} E_{p-1},$$
   where $E_n$ are the Euler zigzag numbers (`1, 1, 1, 2, 5, 16, 61, ...`, OEIS A000111), unified via
   $$\sum_{p \ge 1} \frac{(-1)^{p-1} \mathcal{K}(K_p)}{(p-1)!} x^{p-1} = \frac{d}{dx}\log(\cos x + \sin x) = \tan\!\left(\frac{\pi}{4} - x\right),$$
   which matches Watanabe's single-vertex $\pi/4$ cumulant expansion (`Lemma 5.4`).
3. **Complete-Graph Contraction Vanishing & Exact Cycle Law (`contact_cycle_closed_form`):** For all $p \ge 3$, every contraction $K_p / ij$ isolates the merged vertex $*$, so $\mathcal{K}(K_p / ij) = 0$ and $\mathcal{K}(K_p) = \mathcal{K}(K_p - e)$. For every cycle $C_p$ ($p \ge 3$), $\mathcal{K}(C_p) = (p - 2) 2^{p-1}$.

---

## 2. Two-Sheeted Pinned-Fibre Identity $(\star)$ & Section 12 Exact Audit

Taking $\lim_{R\to\infty} e^{-2R}$ of Theorem 4.2 (`thm:double-identity`) at $h_v = R + it$, $h_u = it$ ($u \ne v$) yields the exact pinned-fibre identity
$$P_{G,v}(t)^2 = P_{H,S}(t) + \sum_{\substack{\mathcal{U}\ne\varnothing \\ v \notin \bigcup\mathcal{U}}} \left(\prod_{U\in\mathcal{U}} D_\epsilon(U)\right) P_{H_{V\setminus\bigcup\mathcal{U}}, S}(t), \qquad S = \pi^{-1}(v).$$
- When $H|_{G-v}$ is trivial, every $D_\epsilon(U)$ with $v \notin U$ vanishes, recovering `Proposition 11.2(ii)` ($P_{H,S} = P_{G,v}^2 \implies \psi_{H,x}(t_G) = \pi$) in one line.
- When $H|_{G-v}$ is nontrivial, our exact polynomial audit on $K_4$ and the dumbbell confirms $(\star)$ identically in $z = e^{2h}$, while also revealing why a naive sign-comparison on $\operatorname{Im} P_{H_W, S}(t_G)$ fails when $H_W$ has a disconnected component whose first zero already precedes $t_G$.

---

## 3. Verification Summary

- **Pure-stdlib zero-float verifier:** [`src/verify_ising_lee_yang_covering_contact_algebra.py`](src/verify_ising_lee_yang_covering_contact_algebra.py) (`python -W error`, `ELAPSED_MS = 1165`, `OVERALL: ALL PASS`)
  - Audited all `33,867` labelled simple graphs on $p \le 6$ (`100%` agreement with subset-sum on $p \le 5$, `2^{p-1} | K(Q)`, `2^{p-1} <= K(Q) <= 2^{p-1} E_{p-1}`), `K(K_1..K_7) = [1, 2, 4, 16, 80, 512, 3904]`, `K(C_3..C_9) = [4, 16, 48, 128, 320, 768, 1792]`, Taylor identity through $x^{10}$, and `281` Parity Lemma systems (including Remark 5.3).
  - Certified Theorem 4.2 & Pinned-Fibre Identity $(\star)$ identically as exact rational polynomials on $C_2..C_4$, $\theta_3$, $K_4$, and the dumbbell.
  - Certified all 5 Section 12 failed-strengthening counterexamples in exact rational arithmetic (including Example 12.1 Table 1 coefficients & Sturm counts, Example 12.2 $N_{C_4}(t_G)=1<2$, Example 12.3 $[q^7]\Delta_1 = -6$, Example 12.4 exact $[w^9]B$ + `(LT-0)` verified through $w^{50}$, and Example 12.5 all `18/18` switches strictly earlier than $t_H$).
  - **Deterministic SHA-256 certificate:** `6d79bcf04b228525c0eb46a0846dce52b56fe9fd71afdf2cc79cfa9decfff7d8` ([`certificates/ising_lee_yang_covering_contact_algebra_cert.json`](certificates/ising_lee_yang_covering_contact_algebra_cert.json)).
- **Zero-dependency Lean 4.36.0 proof:** [`lean/IsingLeeYangCoveringContactAlgebra.lean`](lean/IsingLeeYangCoveringContactAlgebra.lean) (`20/20` theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

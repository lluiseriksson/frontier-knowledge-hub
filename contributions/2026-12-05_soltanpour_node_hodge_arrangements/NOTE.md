# Node Contribution & Mixed Hodge Structures of Semialgebraic Curve Configurations (arXiv:2607.24437)

- **Author:** Abolfazl Soltanpour, *From Regions to Hodge Structures: The Topological Study of semialgebraic Curves Configurations*, arXiv:2607.24437 (`math.AG`, `math.AT`, `math.KT`).
- **Core Results:**
  1. **Node Contribution Invariant $\psi$ & Deletion–Restriction:** Defines $\psi := \frac{1}{2}\sum_i n_i(d_i - 2)$ (where $n_i$ is the number of nodes of multiplicity $d_i$), proving exact region formulas, characteristic polynomial deletion–restriction $\chi(\mathcal{C},t) = \chi(\mathcal{C}',t) - \chi(\mathcal{C}'',t)$ with $\psi(\mathcal{C}) = \psi(\mathcal{C}') + v_0$, and categorified/motivic lifts (`Theorems thm:categorified_dr, thm:motivic_dr`).
  2. **Triple-Point Obstruction & OS-to-$H^2$ Discrepancy:** Shows $k_x = 3$ absence suffices for the simplified Orlik–Solomon type algebra $OS^\bullet(\mathcal{C})$ to factor through cohomology (`Theorem thm:triple_obstruction`), and for line arrangements computes the exact second-cohomology discrepancy
     $$\dim OS^2(\mathcal{C}) - \dim \operatorname{Gr}_4^W H^2(\mathcal{M}(\mathcal{C});\mathbb{C}) = \sum_{x : k_x \ge 4} \binom{k_x - 1}{2}.$$
  3. **Mixed Hodge Weight Decomposition & Binomial Node Invariants:** In normal crossing position, $H^2$ is purely Hodge–Tate iff every curve component has genus $0$, recovering $\dim \operatorname{Gr}_4^W H^2 = \psi$; binomial invariants $\{\Psi_k\}$ satisfy $\psi = \Psi_1 - \Psi_0$ with universal linearly locally additive $\Psi_2$.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_soltanpour_node_hodge_arrangements.py`) testing Varchenko complement Euler characteristic $\chi(\mathcal{M})$, deletion–restriction $\psi(\mathcal{C}) = \psi(\mathcal{C}') + v_0$ on multi-curve configurations, and $\mathrm{Gr}_4^W H^2$ / $OS^2$ discrepancy sums $\sum_{k_x \ge 4}\binom{k_x-1}{2}$.
  - Axiom-free Lean 4.36.0 formalization (`SoltanpourNodeHodgeArrangements.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).

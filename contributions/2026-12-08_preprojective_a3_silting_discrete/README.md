# Silting-Discreteness of the Preprojective Algebra $\Pi(\mathsf{A}_3)$ (`arXiv:2612.10471`)

- **Paper:** *The preprojective algebra of type $\mathsf{A}_3$ is silting-discrete* — Ryoichi Kase (`math.RT`).
- **Core results verified:**
  1. **Silting-discreteness vs. non-silting-discrete Dynkin types (`Theorem 1.1`, `Theorem A.1`):** For non-weakly symmetric Dynkin preprojective algebras, $\Pi(\mathsf{A}_2)$ and $\Pi(\mathsf{A}_3)$ are silting-discrete (every bounded $t$-structure heart is representation-finite via Aihara–Mizuno–Yang bijection), whereas $\Pi(\mathsf{A}_n)$ ($n \ge 4$), $\Pi(\mathsf{D}_{2m+1})$ ($m \ge 2$), and $\Pi(\mathsf{E}_6)$ are NOT silting-discrete.
  2. **Explicit $\Pi(\mathsf{A}_3)$ projective representation, Cartan matrix & dimension $10$ (`Example 2.1`):** Constructed explicit rational matrices representing $a, a^*, b, b^*$ on the $10$-dimensional algebra $\Pi(\mathsf{A}_3) = \Bbbk Q / \langle a a^*, a^* a - b b^*, b^* b \rangle$, verifying all relations, exact projective dimensions $(\dim P_1, \dim P_2, \dim P_3) = (3, 4, 3)$, Cartan matrix entries $\dim \operatorname{Hom}(P_j, P_i)$, and the $\frac{n(n+1)(n+2)}{6}$ law.
  3. **2-term / 3-term silting mutation quiver & Nakayama symmetry (`Figure 1`, `Theorem 2.3`):** Verified exact differential $d^2 = 0$ on the $3$-term silting complexes $P(\begin{smallmatrix} a^* & b \end{smallmatrix}, \begin{smallmatrix} ab \\ 0 \end{smallmatrix})$ from Figure 1, the $27$-branch depth-3 irreducible left mutation tree ($3^3$), and the non-identity Nakayama permutation $\nu(1) = 3, \nu(2) = 2, \nu(3) = 1$.
- **Artifacts:**
  - Exact $\Pi(\mathsf{A}_3)$ matrix-algebra, Cartan & silting-complex verifier: [verify_preprojective_a3_silting_discrete.py](./verify_preprojective_a3_silting_discrete.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [PreprojectiveA3SiltingDiscrete.lean](./lean/PreprojectiveA3SiltingDiscrete.lean)

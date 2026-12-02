# Gelfand-Measure Difference Operator on Young's Lattice: Universal Boundary-Run Telescoping Proof of $D(|Y(\lambda)|) = 1$, Exact Removable-Corner Identity, and Derivative Integrality of $P_{C_2}(x), P_{\mathcal{H}_1}(x)$

## Original Author Attribution & Provenance

- **Source paper:** Guo-Niu Han (IRMA, Université de Strasbourg) & Huan Xiong (Harbin Institute of Technology), *"A Difference Operator Method for Partitions with Respect to the Gelfand Measure"*, [arXiv:2611.41368](https://arxiv.org/abs/2611.41368) (2026).
- **Original authors' core contributions (strictly credited to Guo-Niu Han & Huan Xiong):**
  - Signed up–down difference operator $D g(\lambda) = \sum_{\lambda^+}(g(\lambda^+)-g(\lambda)) + \sum_{\lambda^-}(g(\lambda)-g(\lambda^-))$ on Young's lattice $\mathbb{Y}$, Poissonized Gelfand differentiation identity $\frac{d}{dx}\mathbb{E}_x[g] = \mathbb{E}_x[Dg]$, pointwise nilpotence $D^{R+1}g = 0$ yielding $\mathbb{E}_x[g] = P_g(x)$ with EGF $P_g(x)e^{x+x^2/2}$, derivative integrality $P'_g(x) \in \mathbb{Z}[x]$, and fixed-prefix limit shapes and Gaussian fluctuations.

## Our Formally Verified Exact Algebraic & Combinatorial Theorems (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Universal Boundary-Run Telescoping Proof of $D(|Y(\lambda)|) \equiv 1$ on ALL of Young's Lattice (`gelfand_removable_corners_diff_eq_one_all_partitions`, `gelfand_size_second_diff_eq_two`):**
   Encoding any partition $\lambda \in \mathbb{Y}$ by its arbitrary finite sequence of positive boundary runs $[(a_1, b_1), \dots, (a_k, b_k)]$ ($N^{a_1} E^{b_1} \cdots N^{a_k} E^{b_k}$ bordered by $N^\infty, E^\infty$), proved by list induction over ALL partitions $\lambda \in \mathbb{Y}$ that every interior run-length indicator cancels telescopically, yielding
   $$D(|Y(\lambda)|) = 1, \qquad D(|\lambda|) = 2|Y(\lambda)| + 1, \qquad D^2(|\lambda|) = 2, \qquad D^3(|\lambda|) = 0.$$
2. **Exact Closed-Form Removable-Corner Identity & Involution EGF (`gelfand_size_egf_coeff_all_n`):**
   Immediate corollary of $|Y(\varnothing)| = 0$ and $D(|Y|) \equiv 1$: $P_{|Y|}(x) = x$, hence $\sum_{\lambda \vdash n} f^\lambda |Y(\lambda)| = n I_{n-1}$ for every $n \ge 1$ (alongside $P_{|\lambda|}(x) = x + x^2$ and $\sum_{\lambda \vdash n} f^\lambda |\lambda| = n I_n$).
3. **Exhaustive Young's Lattice Certification ($n = 0 \dots 8$) & Exact Derivative Integrality Witnesses (`han_xiong_involution_and_fig1_532_exact`, axiom-free):**
   Exhaustively verified RSK involution sums $I_n$, Stanley upward/downward branching, corner moments $q_0=1, q_1=0, q_2=2|\lambda|$ (including Figure 1's $\lambda=(5,3,2)$ axiom-free in Lean), $D(|Y|) = 1$ across all 45 partitions up to $n = 7$, and extracted exact degree-4 Gelfand polynomials
   $$P_{C_2}(x) = x^2 + \tfrac{4}{3} x^3 + \tfrac{1}{2} x^4 \;\; (P'_{C_2}(x) = 2x + 4x^2 + 2x^3 \in \mathbb{Z}[x]), \qquad P_{\mathcal{H}_1}(x) = x + 4 x^2 + \tfrac{10}{3} x^3 + \tfrac{3}{2} x^4 \;\; (P'_{\mathcal{H}_1}(x) = 1 + 8x + 10x^2 + 6x^3 \in \mathbb{Z}[x]).$$

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_gelfand_diff_operator_sharp.py`](src/verify_gelfand_diff_operator_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: db7efd6edf2df283`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/GelfandDiffOperatorSharp.lean`](lean/GelfandDiffOperatorSharp.lean) — 4 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).

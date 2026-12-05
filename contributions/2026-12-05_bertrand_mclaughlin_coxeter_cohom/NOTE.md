# Coxeter Cohomology of Symmetric-Group Irreps & Hochschild Homology of Truncated Polynomials (arXiv:2608.11214)

- **Authors:** Hayley Bertrand, Jing Anne McLaughlin, *On the Coxeter Cohomology of Irreducible Representations of Symmetric Groups*, arXiv:2608.11214 (`math.RT`, `math.CO`, `math.KT`).
- **Core Results:**
  1. **Hochschild Homology via Larsen–Lindenstrauss Coxeter Cohomology:** Utilizes the decomposition
     $$\mathrm{HH}_i\bigl(\mathbb{C}[x_1,\dots,x_d]/(x_1,\dots,x_d)^3;\,\mathbb{C}\bigr) \cong \bigoplus_{0 \le j \le i} H_C^j\bigl(S_{i+j},\, (\mathbb{C}^d)^{\otimes(i+j)}\bigr),$$
     bounding Young diagram row depth of contributing $S_n$-irreps by $d$.
  2. **Period-$6$ Polynomiality for $\chi(H_C^*(S_n, V_\lambda))$ (Arbitrary Row Depth):** Extending Bertrand's mod-$3$ polynomiality for two-row diagrams $\lambda = (i, j)$, proves that for any partition $\lambda = (\lambda_1, \lambda_2, \dots, \lambda_k) \vdash n$ satisfying $\lambda_1 - \lambda_2 \ge 6$, there exist six explicit polynomials $p_0, \dots, p_5$ of degree at most $n - \lambda_1 = \sum_{i=2}^k \lambda_i$ such that $\chi(H_C^*(S_n, V_\lambda)) = p_{n \bmod 6}(n)$.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_bertrand_mclaughlin_coxeter_cohom.py`) checking Young diagram partition degree bounds $\sum_{i=2}^k \lambda_i = n - \lambda_1$, Schur–Weyl / Frobenius determinant / hook-length irrep dimensions $\dim V_\lambda = n! / \prod h_\square$ across $n \le 9$, and $d$-row Schur–Weyl multiplicity vanishing whenever $\ell(\lambda) > d$.
  - Axiom-free Lean 4.36.0 formalization (`BertrandMclaughlinCoxeterCohom.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).

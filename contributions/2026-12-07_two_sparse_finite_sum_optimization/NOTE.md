# arXiv:2612.06765 (`cs.DS`) — Two-Sparse Finite-Sum Optimization

- **Title:** Two-Sparse Finite-Sum Optimization
- **Authors:** Shunhua Jiang (ETH Zürich), Lawrence Li (University of Toronto), Aaron Sidford (Stanford University), Chenyi Zhang (Stanford University)
- **arXiv ID:** `2612.06765`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Nearly-Linear Two-Sparse Finite-Sum Runtime (`thm:two_sparse_finite_sum`):** Minimizing $\sum_{i \in [n]} f_i(y)$ over $y \in \mathbb{R}^d$, where each convex $f_i$ depends on at most $2$ coordinates and admits $(\nu_i, R, \Gamma)$-direct bounded-epigraph barrier access with $\nu_i = O(1)$, is solved to $\delta$-accuracy in randomized $\widetilde{O}((d\sqrt{n} + n)\operatorname{polylog}(\Gamma R/\delta))$ time — nearly linear when $n \ge d^2$.
2. **Deterministic Rank-$O(1)$ ERM & Matrix-Multiplication Barrier Improvement (`thm:general_ERM`):** As a structural byproduct, the robust IPM runs deterministically for rank-$r_i = O(1)$ empirical risk minimization in $\widetilde{O}((N^\omega + N^{2.5-\alpha/2} + N^{2+1/6})\log(\Gamma R/\delta))$ time ($N = \sum r_i$, $\omega = 9/4$), whereas the $2$-sparse solver bypasses dense $N^\omega$ via Schur complement data structures and asymmetric proportional sampling.
3. **Convex Generalized Flow Breakthrough (`thm:convex_generalized_flow_informal`):** Applying the $2$-sparse framework improves convex generalized flow on $G=(V,E)$ from Végh's $O(|E|^2)$ to randomized $\widetilde{O}((|V|\sqrt{|E|} + |E|)\log(W/\delta))$ time using dynamic spectral sparsifiers of $2$-sparse Hessians.

## Verification Artifacts
- Exact Python verifier: `verify_two_sparse_finite_sum_optimization.py` (pure stdlib `Fraction` construction of $2$-sparse Hessian $H = \sum_{i=1}^n w_i a_i a_i^T$ from edge-incidence rows with $|\operatorname{supp}(a_i)| \le 2$, exact Schur complement Gaussian elimination $S = H_{BB} - H_{BA} H_{AA}^{-1} H_{AB}$ verifying symmetric positive definiteness and $2$-sparse preservation after elimination, rank bound $N \le 2n$, and dense-regime $d\sqrt{n} \le n$ scaling checks).
- Formal Lean 4.36.0 module: `lean/TwoSparseFiniteSumOpt.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).

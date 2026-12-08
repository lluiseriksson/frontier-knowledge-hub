# Cycle #2008 — Testing Permutation Pattern Freeness with Bounded Alphabet (`arXiv:2612.11639`)

- **Paper:** Harish Chandramouleeswaran, Gopinath Mishra, Nithin Varma, *Testing Permutation Pattern Properties on Arrays with Few Distinct Values*, [`arXiv:2612.11639`](https://arxiv.org/abs/2612.11639) (`cs.DS`).
- **Verification scripts:**
  - Zero-float exact combinatorial/rational verifier: [`verify_permutation_pattern_array_testing.py`](./verify_permutation_pattern_array_testing.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/PermutationPatternArrayTesting.lean`](./lean/PermutationPatternArrayTesting.lean)

## Verified Core Results
1. **Bounded-Alphabet Pattern Freeness & Monotone Pigeonhole Chain Bounds (`thm:informal-monotone-tester`, `thm:informal-general-pattern`):** For arrays $A \in \Sigma^n$ with $|\Sigma| \le r$ distinct values, strict decreasing chain $(k, k-1, \dots, 1)$ is automatically impossible whenever $r < k$, while Hamming distance to $\pi$-freeness obeys exact modification lower bounds from disjoint conflict patterns $\mathrm{dist}_{\pi}(A) \ge c_{\mathrm{disj}}(A) / n$.
2. **Range-Reduction Distance Scaling & RSK/Dilworth Partition Conservation (`thm:informal-range-reduction`):** Partitioning array values across bucket thresholds preserves order-isomorphic pattern containment and witnesses exact Hamming separation between $\pi$-free and $\varepsilon$-far instances.

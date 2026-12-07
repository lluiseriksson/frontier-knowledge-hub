# Cycle 1424 — Tree-Child Network Recurrence & Fuchs-Yu-Zhang Exact Counts

- **arXiv ID**: `2612.06641` (`math.CO`)
- **Authors**: Víctor J. Maciá, Benedikt Stufler
- **Title**: *Full asymptotic enumeration of tree-child networks via an Airy semigroup*

## Key Mathematical Structure
1. **Fuchs-Yu-Zhang Table Recurrence (`eq:b-local`)**: For `r \ge 2` and `1 \le s \le r`:
   `b_{r, s} = \frac{2r + s - 2}{2r + s - 3} b_{r, s - 1} + (2r + s - 2) b_{r - 1, s}`,
   with `a_r = \sum_{s=1}^r b_{r, s}` and `b_{n, n} = (3n - 2) a_{n - 1}`.
2. **Rational Markov-Walk Normalization (`lem:d-recurrence`)**: Under `d_N(m) = \frac{b_{(N+m)/2, (N-m)/2}}{3^{(N+m)/2}((N+m)/2)!}` for `m \in \Lambda_N`, `d_2(0) = 1/3` and for `N \ge 3`:
   `d_N(m) = c^{\downarrow}_{N, m} d_{N - 1}(m + 1) + c^{\uparrow}_{N, m} d_{N - 1}(m - 1)`,
   with `c^{\downarrow}_{N, m} = \frac{3N + m - 4}{3N + m - 6}` and `c^{\uparrow}_{N, m} = \frac{3N + m - 4}{3N + 3m}`.
3. **Exact Maximally Reticulated Network Count (`eq:TC-d-exact-main`)**: `TC_{n, n - 1} = \frac{3^n (n!)^2}{3n - 2} d_{2n}(0)` reproduces `b_{r,s}` integers via zero-float rational recursion.

## Exact & Lean Verification Artifacts
- Exact Python verifier (`Fraction` exact check of `b_{r,s}`, `d_N(m)` bijection, and `TC_{n,n-1}` up to `n=7`, zero float): [verify_tree_child_network_recurrence.py](verify_tree_child_network_recurrence.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [TreeChildNetworkRecurrence.lean](lean/TreeChildNetworkRecurrence.lean)

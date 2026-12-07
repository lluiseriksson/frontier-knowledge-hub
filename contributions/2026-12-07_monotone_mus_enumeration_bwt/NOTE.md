# arXiv:2612.07135 (`cs.DS`) — Monotone Enumeration of Minimal Unique Substrings in Compressed Space

- **Title:** Monotone Enumeration of Minimal Unique Substrings in Compressed Space
- **Authors:** Tomohiro I, Dominik Köppl
- **arXiv ID:** `2612.07135`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Staircase Framework & Sample-Merged Plateau (`lem:D`, `lem:plateau`):** Defining $R(i)$ as the smallest end position such that $T[i..R(i)]$ is unique (with $R(i) = i + D_T(i) \le n$ when finite), merging the $O(r)$ predecessor/successor PLCP sample lists $\mathcal{A}, \mathcal{B}$ partitions $[1..n]$ into $O(r)$ refined intervals $J=[j..j']$ on which $R(i) = \eta_J = \max(j_A+A(j_A), j_B+B(j_B))$ stays constant.
2. **Endpoint-Jump MUS Characterization (`lem:jump`):** Every MUS of $T$ is characterized monotonically: $[i..R(i)]$ is a MUS if and only if $R(i) < R(i+1)$ (with $R(n+1) = \infty$). Inside a constant-endpoint plateau no strict increase can occur, so each refined interval emits at most one MUS at its rightmost position $j'$.
3. **Optimal Compressed-Space Algorithms (`thm:main`):** Using the $O(r)$-word sampled PLCP lists achieves deterministic left-to-right MUS enumeration in $O(r)$ time and $O(1)$ additional working words ($k = |\mathrm{MUS}(T)| < 2r$), and RLBWT augmentation constructs these lists deterministically in $O(r \log^4 n)$ time and $O(r)$ space.

## Verification Artifacts
- Exact Python verifier: `verify_monotone_mus_enumeration_bwt.py` (pure stdlib string verification on `"mississippi$"` and `"abracadabra$"`, checking $D_T(i)$, $R(i) = i + D_T(i)$, monotonicity $R(i) \le R(i+1)$, `lem:jump` iff equivalence with true MUS intervals, refined-interval constancy, and BWT run bound $k < 2r$).
- Formal Lean 4.36.0 module: `lean/MonotoneMusEnumerationBWT.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).

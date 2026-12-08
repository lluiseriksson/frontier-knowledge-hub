# Research Pack: arXiv:2612.10913 (`ModifiedTodaBihamiltonianHierarchy`)

- **Paper:** `arXiv:2612.10913` (`nlin.SI`)
- **Title:** Bi-Hamiltonian Structures of the modified Toda Hierarchy: Bigraded Reductions and Logarithmic Flows
- **Authors:** Yi Yang
- **Sweep / Cycle:** `SW=19952` / `Cycle #1945` / `OPP-2026-12-08-19982`

## Summary of Exact-Q & Constructive Lean Content
We formalize the exact Poisson-bracket, Lie-bracket splitting, and bi-Hamiltonian recursion identities underlying the modified Toda hierarchy (`cor:relation`, `thm:twopoisson`, `mth:bihamiltonian`): the splitting commutator balance $[A_{\Delta^*,\ge 1}, B]_{\Delta,\ge 1} + [A, B_{\Delta,\ge 1}]_{\Delta^*,\ge 1} + [B_{\Delta,\ge 1}, A_{\Delta^*,\ge 1}] = 0$, classic skew/symmetric $R$-matrix decomposition $R = A_1 + S_1 = A_2 + S_2$ with $A_i^* = -A_i$ and $S_1^* = S_2$, Jacobi/Poisson antisymmetry of the linear and quadratic brackets $\{F, G\}_1$ and $\{F, G\}_2$, and exact finite-matrix Toda Lax flows $[L, B_k]$ trace-power conservation $\mathrm{Tr}(L^m)$ in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_modified_toda_bihamiltonian_hierarchy.py` — Pure-stdlib zero-float exact rational Lax & Lie-algebra verifier.
- `lean/ModifiedTodaBihamiltonianHierarchy.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.

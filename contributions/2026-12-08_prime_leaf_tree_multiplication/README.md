# Research Pack: arXiv:2612.10941 (`PrimeLeafTreeMultiplication`)

- **Paper:** `arXiv:2612.10941` (`cond-mat.stat-mech`)
- **Title:** Prime-Leaf Tree Theory - Arithmetic as the statistical mechanics of multiplication histories
- **Authors:** Giuseppe Barbalinardo
- **Sweep / Cycle:** `SW=19950` / `Cycle #1943` / `OPP-2026-12-08-19980`

## Summary of Exact-Q & Constructive Lean Content
We formalize Giuseppe Barbalinardo's exact enumerative combinatorics of prime-leaf multiplication trees and Dirichlet generating functions (`prop:fta`, `prop:gT`, `prop:gW`, `prop:gB`, `thm:funceq`): the planar tree count $g_{\mathcal{T}}(n) = C_{\Omega(n)-1} \frac{\Omega(n)!}{\prod_p \alpha_p!}$ via Catalan numbers $C_k = \frac{1}{k+1}\binom{2k}{k}$, the multinomial word recurrence $g_{\mathcal{W}}(n) = \sum_{p \mid n} g_{\mathcal{W}}(n/p)$ (OEIS A008480), the non-planar tree recursion $g_{\mathcal{B}}(n) = \frac{1}{2}\sum_{d \mid n,\, 1<d<n} g_{\mathcal{B}}(d) g_{\mathcal{B}}(n/d) + \frac{1}{2}[n = m^2] g_{\mathcal{B}}(\sqrt n)$ yielding the Wedderburn--Etherington sequence $1, 1, 1, 2, 3, 6, 11, 23, \dots$ on prime powers $p^k$, and the algebraic Dirichlet series relation $Z_{\mathcal{T}}(s) = P(s) + Z_{\mathcal{T}}(s)^2$ in pure-stdlib exact integer Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_prime_leaf_tree_multiplication.py` — Pure-stdlib zero-float exact integer verifier.
- `lean/PrimeLeafTreeMultiplication.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.

# Research Pack: arXiv:2612.10952 (`SubdeterminantMaxEntropyReduction`)

- **Paper:** `arXiv:2612.10952` (`math.OC`)
- **Title:** Maximizing absolute subdeterminants: reductions to maximum-entropy sampling and the linx relaxation
- **Authors:** Kurt Anstreicher, Marcia Fampa, Jon Lee, Yongchun Li, Gabriel Ponte
- **Sweep / Cycle:** `SW=19938` / `Cycle #1931` / `OPP-2026-12-08-19968`

## Summary of Exact-Q & Constructive Lean Content
We formalize the exact matrix-algebraic foundations of absolute-subdeterminant maximization and sparse Moore-Penrose generalized inverses: the four Penrose equations (P1)–(P4) ($A H A = A$, $H A H = H$, $(AH)^\top = AH$, $(HA)^\top = HA$), explicit rank-$r$ construction (`rbyrsol`) via any nonsingular $r \times r$ minor $A[S, T]$ producing a sparse reflexive inverse $\mathrm{nnz}(H) \le r^2$, uniqueness of $A^\dag$, and the rank-factorization identity $|\det C[S, T]|^2 = \det((FF^\top)[S, S]) \det((GG^\top)[T, T])$ (`thm:sr`) in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_subdeterminant_max_entropy_reduction.py` — Pure-stdlib zero-float exact rational linear-algebra verifier.
- `lean/SubdeterminantMaxEntropyReduction.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.

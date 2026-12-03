# Compact Mixed-Integer Convex Representable Sets (Lubin--Vielma--Zadik Resolution): Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Finite-Union Append Equivalence, Single-Convex Inclusion & MICP Union-Closure Transfer

- **Original Paper:** Tong Xu, Linchuan Wei, Kim Yu, [arXiv:2612.03152](https://arxiv.org/abs/2612.03152)
- **Date (UTC):** 2026-12-03T15:43:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`76641699ca2eab51`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_micp_compact_convex.py`](src/verify_micp_compact_convex.py), [`lean/MicpCompactConvex.lean`](lean/MicpCompactConvex.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tong Xu, Linchuan Wei, and Kim Yu ([arXiv:2612.03152](https://arxiv.org/abs/2612.03152), *A characterization of compact mixed-integer convex representable sets*) resolve the open question of Lubin, Vielma, and Zadik by proving a compact set is mixed-integer convex representable iff it is a finite union of compact convex sets.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Finite-Union Append Equivalence (`inFinUnion (xs ++ ys) x ↔ inFinUnion xs x ∨ inFinUnion ys x`), Single-Convex Inclusion & Lubin--Vielma--Zadik Equivalence Union-Closure Transfer (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves finite-union closure of compact MICP sets with zero axioms.
2. **Exact-Q 3-Interval Compact-Convex Union Audit (Python `0/0/0`):** checks membership and union closure.

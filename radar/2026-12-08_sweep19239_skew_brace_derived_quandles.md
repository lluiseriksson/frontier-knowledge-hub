# Sweep #19239 — z-Deformation Alexander Quandles, ell-Equations & Cyclic Multiplicative Group Dichotomy (`arXiv:2612.08654`, Cycle #1677)

- **Date:** 2026-12-08
- **Paper:** *On quandles obtained from skew braces*, `arXiv:2612.08654` (`Quantum Algebra, Skew Braces & Knot Quandles (math.GR, math.QA, math.GT)`)
- **Contribution:** [#17848 — `contributions/2026-12-08_skew_brace_derived_quandles/NOTE.md`](../contributions/2026-12-08_skew_brace_derived_quandles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19269` | **Lemma ID:** `LEM-2026-12-08-333317036`
- **Verification:** **CLEAN PASS** — python -W error verify_skew_brace_derived_quandles.py -> CHECKS=589/589, OVERALL: ALL PASS; lean -DwarningAsError=true SkewBraceDerivedQuandles.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `53652e897fb89fe8af329a8603474331b8cc58a8a4156bf525419884cfc78fa0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive verification of Theorem C ell-representation equations ell(a+ell(a)b)=ell(a)ell(b) and (ell(a)-1)z=(m-1)a over C_n, left brace distributivity, and Alexander quandle Q(n, m) axioms
Exact verification of affine family ell(a)=1+ca <-> rad(n)|c across 2 <= n <= 30, non-generator stabilizer subgroups K_z, and concrete small skew braces skb(4,2), skb(8,5), (12,7)
Complete element-order spectrum check of Rump dichotomy prop:multgroup across 2 <= n <= 36 confirming (C_n, o) === C_{n/2} x C_2 iff 4|n and m === 3 (mod 4) else C_n alongside 20 Lean 4.36.0 theorems

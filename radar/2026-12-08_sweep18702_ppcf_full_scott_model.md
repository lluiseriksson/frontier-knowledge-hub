# Sweep #18702 — Full Scott Equational Abstraction & Order-1 Reflection Boundary in pPCF (`arXiv:2612.09764`, Cycle #1585)

- **Date:** 2026-12-08
- **Paper:** *Probabilistic PCF in the Full Scott Model: Full Abstraction, Type Isomorphisms, and Definability*, `arXiv:2612.09764` (`Programming Language Semantics, Domain Theory & Probabilistic PCF (cs.LO, math.LO)`)
- **Contribution:** [#17435 — `contributions/2026-12-08_ppcf_full_scott_model/NOTE.md`](../contributions/2026-12-08_ppcf_full_scott_model/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18732` | **Lemma ID:** `LEM-2026-12-08-333316944`
- **Verification:** **CLEAN PASS** — python -W error verify_ppcf_full_scott_model.py -> CHECKS=101/101, OVERALL: ALL PASS; lean -DwarningAsError=true PpcfFullScottModel.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `2081b0286d0b9941ac28c16ab09d1420e6d4a02a550144a3854c46d832189a18`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q Markov chain verification of fair-coin depth-k rejection sampling recovering arbitrary rational coins a/b with exact conserved step mass acc + live == 1
Exact call-by-name independent re-evaluation verification giving p^2 vs shared p and second-order polynomial incomparability separating order <= 1 vs >= 2 reflection
Exact absorbing ground kernel K_abs^k monotone convergence h_k(M,n) + live_k == 1 across 101 rational checks

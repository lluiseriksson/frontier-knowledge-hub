# Sweep #5195 — 2-Knot Stabilization & Algebraic Unknotting Groups (`arXiv:2612.06088`, Cycle #384)

- **Date:** 2026-12-04
- **Paper:** *Topological stabilization and algebraic unknotting numbers of 2-knots*, `arXiv:2612.06088` (`math.GT`)
- **Contribution:** [#5049 — `contributions/2026-12-04_knot_stabilization_groups/NOTE.md`](../contributions/2026-12-04_knot_stabilization_groups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5220` | **Lemma ID:** `LEM-2026-12-04-333315744`
- **Verification:** **CLEAN PASS** — Exact SL(2,5) (120 elts), Q8 x C_n Burnside/Ncl quotients, S4/A5 ranks, outer involution failure, & Burau braids all pass (SHA-256 `3f36fb3f492d393c6a4dc932a7a3e6c18b6f80b71642e6e5e7be2f070662e2bb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Constructed all 120 elements of SL(2,5) mod 5, verified the Cayley-Hamilton trace-to-order correspondence across all 118 noncentral elements, and confirmed all coprime witness pairs in Table 1 ((3,5), (3,4), (5,6)) normally generate I*.
- Constructed Q8 x C_n (n=3,5,7,9) monodromy groups, verifying delta_h / kappa_h phi-invariant normal closure sizes 8*gcd(n,a) vs gcd(n,a), Burnside fixed sums 18*(n+1), coherent class count 3*(n+1)/2, and unknotting count phi_E(n)/2.
- Exhaustively checked S4/A5 rank generators, outer-involution (12) non-generation across 3,600 pairs in A5, Q8 x C3 cocycle identity, and Burau t=2 traces of T(3,4)/T(3,5) crossing-change braids, alongside 20/20 Lean 4.36.0 theorems.

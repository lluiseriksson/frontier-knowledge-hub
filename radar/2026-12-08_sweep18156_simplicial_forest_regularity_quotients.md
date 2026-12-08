# Sweep #18156 — Forest Power Normal Equality, Regularity Ceiling & Codimension-1 Counterexamples to Kumar-Kumar (`arXiv:2612.07297`, Cycle #1484)

- **Date:** 2026-12-08
- **Paper:** *Regularity and Linear Quotients of Powers of Facet Ideals of Simplicial Forests*, `arXiv:2612.07297` (`math.CO`)
- **Contribution:** [#16984 — `contributions/2026-12-08_simplicial_forest_regularity_quotients/NOTE.md`](../contributions/2026-12-08_simplicial_forest_regularity_quotients/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18186` | **Lemma ID:** `LEM-2026-12-08-333316843`
- **Verification:** **CLEAN PASS** — exact combinatorial leaf-order, colon Q1/Q3, S^1 nerve & Kumar-Kumar violation verifier (SHA-256 `0890f12ca331b22348024f2403ab72b09afc72e37abfefdfa99209b92b3cfce1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Facet ideals of nonempty simplicial forests satisfy I^s = bar(I^s) = I^(s) and reg I^s <= s*D + min(s, n+1)*(r - D) <= s*r, hitting s*r iff r = D.
- Explicit 10-facet, 12-vertex pure 2-dimensional tree Example 6.2 verifies leaf nesting, codim-1 ridge connectivity, exact colons Q_1/Q_3, and S^1 nerve tilde_chi = -1.
- Adjoining D-3 vertices disproves Kumar-Kumar's Conjecture 4.10 for all D >= 3, s >= 2 via reg I_D^s >= Ds + 3 > Ds + 2 = (s-1)D + reg I_D.

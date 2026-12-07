# Sweep #15284 — Homology and K-Theory of Self-Similar Graph Algebras (`arXiv:2509.18702`, Cycle #1282)

- **Date:** 2026-12-07
- **Paper:** *An overview on self-similar graphs, their generalizations, and their associated algebras*, `arXiv:2509.18702` (`math.OA`)
- **Contribution:** [#14286 — `contributions/2026-12-07_pardo_self_similar_graphs_ktheory/NOTE.md`](../contributions/2026-12-07_pardo_self_similar_graphs_ktheory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15314` | **Lemma ID:** `LEM-2026-12-07-333316641`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`3694/3694` exact-Z checks, SHA-256 `5b53e3f5...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `5b53e3f5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked 1-cocycle identity (hg)|_e = h|_{g(e)} g|_e, Prop 2.6 relation associativity, and transfer Phi_1(g)=g for k=2,3,5 odometers.
Implemented pure-integer Smith Normal Form to confirm Corollary 6.3 homology/K-theory on Cuntz O_n, Katsura(n,1), 3x3 singular-source graphs, and torsion matrices.
Formalized 20 zero-axiom Lean 4.36.0 theorems for odometer cocycle transfers, Katsura admissibility, determinant identities, and Euler balance.

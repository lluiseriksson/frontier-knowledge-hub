# An infinite family of non-diagonalizable vertex-primitive arc-transitive digraphs (`arXiv:2612.10138`)

- **Cycle:** `#2680` | **Contrib:** `#21915` | **Sweep:** `#24246`
- **Opportunity ID:** `OPP-2026-12-09-24151`
- **Domain:** `Combinatorics & Algebraic Graph Theory, PSL(2,q) Orbit Digraphs (math.CO)`
- **Python Verifier (`-W error`):** [`verify_psl2_arc_transitive_digraph.py`](./verify_psl2_arc_transitive_digraph.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1cded5f9546184b0bb01094dd598bed242bf3348e9c4e87166c6220fff031fb8`
- **Lean 4.36.0 Module:** [`lean/Psl2ArcTransitiveDigraph.lean`](./lean/Psl2ArcTransitiveDigraph.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies SL(2,q) unipotent conjugacy orbit |O_q| = (q^2 - 1)/2, triality involution psi^3 = id, and conjugation equivariance psi^{-1} gamma_x psi = gamma_x.

- Verified 3 exact modular SL(2,p) (p=3,5,7) unipotent conjugacy orbits (sizes 4, 12, 24) and psi^3 = id equivariance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including unipotent_orbit_divides_sl2, orbit_double_even_for_odd_q, and psi_cube_returns_to_origin (ALL_ZERO_BAD)

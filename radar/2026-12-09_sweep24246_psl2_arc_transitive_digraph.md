# Sweep #24246 — An infinite family of non-diagonalizable vertex-primitive arc-transitive digraphs (`arXiv:2612.10138`, Cycle #2680)

- **Date:** 2026-12-09
- **Paper:** *An infinite family of non-diagonalizable vertex-primitive arc-transitive digraphs*, `arXiv:2612.10138` (`Combinatorics & Algebraic Graph Theory, PSL(2,q) Orbit Digraphs (math.CO)`)
- **Contribution:** [#21915 — `contributions/2026-12-09_psl2_arc_transitive_digraph/NOTE.md`](../contributions/2026-12-09_psl2_arc_transitive_digraph/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24151` | **Verifier SHA-256:** `1cded5f9546184b0bb01094dd598bed242bf3348e9c4e87166c6220fff031fb8`
- **Verification:** **CLEAN PASS** — `python -W error verify_psl2_arc_transitive_digraph.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Psl2ArcTransitiveDigraph.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact modular SL(2,p) (p=3,5,7) unipotent conjugacy orbits (sizes 4, 12, 24) and psi^3 = id equivariance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including unipotent_orbit_divides_sl2, orbit_double_even_for_odd_q, and psi_cube_returns_to_origin (ALL_ZERO_BAD)

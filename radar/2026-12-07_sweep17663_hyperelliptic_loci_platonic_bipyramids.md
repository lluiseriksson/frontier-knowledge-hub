# Sweep #17663 — Hyperelliptic Loci and Platonic Bipyramids (`arXiv:2612.06466`, Cycle #1436)

- **Date:** 2026-12-07
- **Paper:** *Hyperelliptic Loci in Higher Genus: A General Theory, the Platonic Bipyramids, and Closed Forms*, `arXiv:2612.06466` (`math.GT / math.CO / math.CV`)
- **Contribution:** [#16516 — `contributions/2026-12-07_hyperelliptic_loci_platonic_bipyramids/NOTE.md`](../contributions/2026-12-07_hyperelliptic_loci_platonic_bipyramids/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17693` | **Lemma ID:** `LEM-2026-12-07-333316795`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact Euler topology, dihedral curvature & Q(sqrt d) polynomial verifier (SHA-256 `a4c8c1545d19106822d17b47e9ed250a5f39b35f5d2e086be3e0993b4ddb1e85`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Realized uniform Platonic equilateral triangulations for octahedron (cosh ell = 1+sqrt(2)) and icosahedron (cosh ell = 2+sqrt(5)).
Constructed exact realizations of 2g-gonal bipyramids T_g (V=2g+2, E=6g, F=4g, dual prism P_g) across all genera g>=2 via 4g isosceles hyperbolic triangles.
Derived closed forms cosh(ell_1)=cot(pi/(4g)) and cosh(ell_2)=1+2cos(pi/(2g)), specializing at g=3 to 2+sqrt(3) and 1+sqrt(3).

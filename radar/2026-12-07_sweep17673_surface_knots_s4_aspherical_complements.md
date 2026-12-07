# Sweep #17673 — Surface Knots in S^4 with Aspherical Complements (`arXiv:2612.07915`, Cycle #1446)

- **Date:** 2026-12-07
- **Paper:** *Surface knots in S^4 with aspherical complements*, `arXiv:2612.07915` (`math.GT`)
- **Contribution:** [#16526 — `contributions/2026-12-07_surface_knots_s4_aspherical_complements/NOTE.md`](../contributions/2026-12-07_surface_knots_s4_aspherical_complements/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17703` | **Lemma ID:** `LEM-2026-12-07-333316805`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact 4-block quotient, framing det & SW quadratic difference verifier (SHA-256 `187e921ae660f9fb6116d7d36208759ff76061b3bb6cc0477f636449b34c0775`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructed smooth closed orientable surfaces F_g in S^4 for every genus g >= 1 with aspherical exteriors E(F_g) via equivariant torus surgeries on Sigma_2 x Sigma_2.
Distinguished infinitely many pairwise nondiffeomorphic genus-1 exteriors with incompressible Z^3 boundary via Seiberg-Witten invariant quadratic growth a + b n + c n^2 (c = +-1).
Established homological irreducibility via rk H_2(E(F_g)) = 2g > 2h for all lower genera h < g.

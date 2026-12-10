# General linear groups over Leavitt path algebras: Normal structure and isomorphisms (`arXiv:2612.08788`)

- **Cycle:** `#3201` | **Contrib:** `#25456` | **Sweep:** `#28327`
- **Opportunity ID:** `OPP-2026-12-10-28232`
- **Domain:** `Rings and Algebras (math.RA)`
- **Python Verifier (`-W error`):** [`verify_leavitt_gln_normal.py`](./verify_leavitt_gln_normal.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fa7007ba58872174f203523dc42b9862c35b6f8e492084edba78f0a7ff3b0409`
- **Lean 4.36.0 Module:** [`LeavittGlnNormal.lean`](./LeavittGlnNormal.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 3x3 elementary transvection Steinberg commutator [t_{01}(a), t_{12}(b)] = t_{02}(a*b) cor:finite, diagonal congruence conjugation invariance eq:sand, and relative Bezout unimodularity lem:relative-stable-rank.

- Verified 3 exact-Q GL_n(L) structure suites confirming unit-determinant Steinberg commutators, congruence sandwich conjugation, and Bezout stable-rank witness
- Formalized 20 Init-only Lean 4.36.0 theorems including steinberg_transvection_commutator, sandwich_norm_inclusion, and normal_subgroup_conjugate_id (ALL_ZERO_BAD)

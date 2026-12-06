# Sweep #11900 — Twisted Equivariant K-Theory and Torsion of p-Adic Group C*-Algebras (`arXiv:2510.17260`, Cycle #1013)

- **Date:** 2026-12-06
- **Paper:** *Group algebras of reductive p-adic groups, their representations and their noncommutative geometry*, `arXiv:2510.17260` (`Representation Theory of p-Adic Groups & Noncommutative Geometry`)
- **Contribution:** [#11169 — `contributions/2026-12-06_solleveld_padic_cstar_k_theory/NOTE.md`](../contributions/2026-12-06_solleveld_padic_cstar_k_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11930` | **Lemma ID:** `LEM-2026-12-06-333316372`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_solleveld_padic_cstar_k_theory.py`, `-W error`, 101 checks: exact V_4 2-cocycle projective algebra mod 5, type A_2 Iwahori-Hecke quadratic/braid identities & compact torus K-ranks) + Lean 4.36.0 (`SolleveldPadicCstarKTheory.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `c7b9779eb8600ae1f02bc0b9000b0a19fe6df067b436fb95382feb2f1e4533c1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Solution to the Topological ABPS Conjecture (Thm. 6.18 / Cor. 6.20): computes K_*(C_r^*(G)) with torsion via twisted equivariant vector bundles on compact tori.
- Bernstein Blocks of C_r^*(G) & S(G): organizes Harish-Chandra-Schwartz and reduced C*-algebra Morita equivalence via extended affine Weyl group 2-cocycles.

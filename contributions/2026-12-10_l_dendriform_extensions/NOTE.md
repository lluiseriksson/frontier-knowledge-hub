# Extending structures for L-dendriform algebras (`arXiv:2612.09321`)

- **Cycle:** `#3006` | **Contrib:** `#24521` | **Sweep:** `#27242`
- **Opportunity ID:** `OPP-2026-12-10-27147`
- **Domain:** `Rings and Algebras & Non-Associative Structures (math.RA)`
- **Python Verifier (`-W error`):** [`verify_l_dendriform.py`](./verify_l_dendriform.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=59bc3641a2ee4bee08e09695925f31d23334eae1b261c1101b69bf2853197e52`
- **Lean 4.36.0 Module:** [`LDendriformExtensions.lean`](./LDendriformExtensions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 2D L-dendriform defining axioms (L1) and (L2) on basis e_2 |> e_2 = e_2, e_1 <| e_2 = e_1, left pre-Lie associator symmetry prop:twoprelie, commutator identity [x,y]_o = [x,y]_bullet, and negative dual pairing eq:negative-dual.

- Verified 3 exact-Q suites covering L1/L2 dendriform identities, left pre-Lie associator symmetry, and dual representation anti-pairing
- Formalized 20 Init-only Lean 4.36.0 theorems including ldend_L1_comp2, prelie_assoc_comp1, and commutator_circ_eq_bullet_1 (ALL_ZERO_BAD)

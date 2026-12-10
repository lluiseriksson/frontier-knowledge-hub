# IA Automorphisms of Free Metabelian Associative Algebras (`arXiv:2612.10022`)

- **Cycle:** `#2726` | **Contrib:** `#22746` | **Sweep:** `#25182`
- **Opportunity ID:** `OPP-2026-12-09-25087`
- **Domain:** `Rings and Algebras, Free Metabelian IA Automorphisms & Magnus Embedding (math.RA)`
- **Python Verifier (`-W error`):** [`verify_metabelian_ia_aut.py`](./verify_metabelian_ia_aut.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=577ea2f985f8a0a51379e4cf3bc54fdad80884efe945a939cbe713e7a5d9c924`
- **Lean 4.36.0 Module:** [`lean/MetabelianAssociativeIA.lean`](./lean/MetabelianAssociativeIA.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Magnus upper-triangular associative embedding, SL_2 Fox stabilizer det(I + u*v) = 1 & d*A = d, and unipotent commutativity.

- Verified 3 exact-Q suites covering associative Magnus matrix products, SL_2(R_n) Fox stabilizer transvections, and exact inverses
- Formalized 20 Init-only Lean 4.36.0 theorems including magMul_assoc, fox_transvection_sl2_det, and unipotent_commutes (ALL_ZERO_BAD)

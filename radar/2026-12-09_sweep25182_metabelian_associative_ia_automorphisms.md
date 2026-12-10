# Sweep #25182 — IA Automorphisms of Free Metabelian Associative Algebras (`arXiv:2612.10022`, Cycle #2726)

- **Date:** 2026-12-09
- **Paper:** *IA Automorphisms of Free Metabelian Associative Algebras*, `arXiv:2612.10022` (`Rings and Algebras, Free Metabelian IA Automorphisms & Magnus Embedding (math.RA)`)
- **Contribution:** [#22746 — `contributions/2026-12-09_metabelian_associative_ia_automorphisms/NOTE.md`](../contributions/2026-12-09_metabelian_associative_ia_automorphisms/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25087` | **Verifier SHA-256:** `577ea2f985f8a0a51379e4cf3bc54fdad80884efe945a939cbe713e7a5d9c924`
- **Verification:** **CLEAN PASS** — `python -W error verify_metabelian_ia_aut.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MetabelianAssociativeIA.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering associative Magnus matrix products, SL_2(R_n) Fox stabilizer transvections, and exact inverses
- Formalized 20 Init-only Lean 4.36.0 theorems including magMul_assoc, fox_transvection_sl2_det, and unipotent_commutes (ALL_ZERO_BAD)

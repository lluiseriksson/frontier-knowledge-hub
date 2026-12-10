# Sweep #28879 — Sarkisov links coming from blowups of P^4 along smooth surfaces of low degree (`arXiv:2612.08447`, Cycle #3308)

- **Date:** 2026-12-10
- **Paper:** *Sarkisov links coming from blowups of P^4 along smooth surfaces of low degree*, `arXiv:2612.08447` (`Algebraic Geometry (math.AG)`)
- **Contribution:** [#25893 — `contributions/2026-12-10_sarkisov_links_p4_blowups/NOTE.md`](../contributions/2026-12-10_sarkisov_links_p4_blowups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28784` | **Verifier SHA-256:** `25bfc7503769c1bd5a9bfe8def7ae49162ea713c67c3c6fc3a5dca26f8005c79`
- **Verification:** **CLEAN PASS** — `python -W error verify_sarkisov_links_p4_blowups.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SarkisovLinksP4Blowups.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q algebraic-geometry suites confirming syzygy block kernel annihilation, Koszul/Noether invariants chi=6 and c2=64 for S_{2,4}, and Picard rank 2
- Formalized 20 Init-only Lean 4.36.0 theorems including kernel_rank_sum, block_kernel_annihilation, and noether_c2_s24 (ALL_ZERO_BAD)

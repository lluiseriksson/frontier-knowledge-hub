# Sarkisov links coming from blowups of P^4 along smooth surfaces of low degree (`arXiv:2612.08447`)

- **Cycle:** `#3308` | **Contrib:** `#25893` | **Sweep:** `#28879`
- **Opportunity ID:** `OPP-2026-12-10-28784`
- **Domain:** `Algebraic Geometry (math.AG)`
- **Python Verifier (`-W error`):** [`verify_sarkisov_links_p4_blowups.py`](./verify_sarkisov_links_p4_blowups.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=25bfc7503769c1bd5a9bfe8def7ae49162ea713c67c3c6fc3a5dca26f8005c79`
- **Lean 4.36.0 Module:** [`SarkisovLinksP4Blowups.lean`](./SarkisovLinksP4Blowups.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rational syzygy block matrix kernel M(y) v = 0 via -A^{-1} B (thm:degree8classification), complete intersection S_{2,4} Koszul Euler characteristic chi = 6 and Noether Chern class c2 = 64 (thm:main_theorem), and blowup Picard rank rho = 2.

- Verified 3 exact-Q algebraic-geometry suites confirming syzygy block kernel annihilation, Koszul/Noether invariants chi=6 and c2=64 for S_{2,4}, and Picard rank 2
- Formalized 20 Init-only Lean 4.36.0 theorems including kernel_rank_sum, block_kernel_annihilation, and noether_c2_s24 (ALL_ZERO_BAD)

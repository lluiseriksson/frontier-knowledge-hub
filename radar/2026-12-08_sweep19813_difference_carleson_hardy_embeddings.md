# Sweep #19813 — Difference Carleson Measures on Hardy Spaces (`arXiv:2612.11486`, Cycle #1806)

- **Date:** 2026-12-08
- **Paper:** *Difference Carleson Measures on Hardy Spaces*, `arXiv:2612.11486` (`Complex Analysis & Operator Theory (math.CV)`)
- **Contribution:** [#18317 — `contributions/2026-12-08_difference_carleson_hardy_embeddings/NOTE.md`](../contributions/2026-12-08_difference_carleson_hardy_embeddings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19843` | **Verifier SHA-256:** `f0da6a5f00c4913f13df180e162dab00badfbe9ab2366ac4251fafec6ee68268`
- **Verification:** **CLEAN PASS** — `python -W error verify_difference_carleson_hardy_embeddings.py` -> `CHECKS=18`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DifferenceCarlesonHardyEmbeddings.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Hardy polynomial norm comparisons, boundary marginal domination eta_partial(E) <= 2 A m(E), Szego kernel difference factorization, and essential norm sandwiches
- Formalized 20 Init-only Lean 4.36.0 theorems for linearity of difference evaluation, boundary marginal monotonicity, and essential-to-operator norm ordering (ALL_ZERO_BAD)

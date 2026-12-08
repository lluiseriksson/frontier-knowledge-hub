# Difference Carleson Measures on Hardy Spaces (`arXiv:2612.11486`)

- **Cycle:** `#1806` | **Contrib:** `#18317` | **Sweep:** `#19813`
- **Opportunity ID:** `OPP-2026-12-08-19843`
- **Domain:** `Complex Analysis & Operator Theory (math.CV)`
- **Python Verifier (`-W error`):** [`verify_difference_carleson_hardy_embeddings.py`](./verify_difference_carleson_hardy_embeddings.py) — `CHECKS=18`, `OVERALL: ALL PASS`, `CERT_SHA256=f0da6a5f00c4913f13df180e162dab00badfbe9ab2366ac4251fafec6ee68268`
- **Lean 4.36.0 Module:** [`lean/DifferenceCarlesonHardyEmbeddings.lean`](./lean/DifferenceCarlesonHardyEmbeddings.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes boundedness, compactness, and essential norm ||Delta_mu||_e = 1 <= ||Delta_mu|| <= 1 + eps for difference Carleson embeddings H^p -> L^p(mu) with vanishing kernel test failure on H^2.

- Verified exact Q Hardy polynomial norm comparisons, boundary marginal domination eta_partial(E) <= 2 A m(E), Szego kernel difference factorization, and essential norm sandwiches
- Formalized 20 Init-only Lean 4.36.0 theorems for linearity of difference evaluation, boundary marginal monotonicity, and essential-to-operator norm ordering (ALL_ZERO_BAD)

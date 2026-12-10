# Special Double Coverings of Hyperelliptic Curves (`arXiv:2612.08870`)

- **Cycle:** `#3174` | **Contrib:** `#25429` | **Sweep:** `#28300`
- **Opportunity ID:** `OPP-2026-12-10-28205`
- **Domain:** `Algebraic Geometry (math.AG)`
- **Python Verifier (`-W error`):** [`verify_hyperelliptic_double_covers.py`](./verify_hyperelliptic_double_covers.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=395667ed537b6c2134b462b5c94defa9416644fea20934af67f0e4b52a62062a`
- **Lean 4.36.0 Module:** [`HyperellipticDoubleCovers.lean`](./HyperellipticDoubleCovers.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Klein-4 Accola-Kani-Rosen genus relation g(C) = g(H) + g(C/<sigma>) + g(C/<tau*sigma>) eq:q, tower degree count d_{g,n,m} and 10 compatible covers at (2, 1) eq:compatible-cover-count, and |(S_3 x S_3)>|Z/2| = 72 eq:seven.

- Verified 3 exact algebraic-curve suites confirming Riemann-Hurwitz Klein-4 genus decomposition, compatible cover counts (10 at g=2, n=1), and group order 72
- Formalized 20 Init-only Lean 4.36.0 theorems including accola_kani_rosen_genus_cleared, genus_cover_positive, and fixed_point_partition_sum (ALL_ZERO_BAD)

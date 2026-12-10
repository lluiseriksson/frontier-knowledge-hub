# Sweep #29386 — Flexibility of products of affine varieties (`arXiv:2612.15476`, Cycle #3370)

- **Date:** 2026-12-10
- **Paper:** *Flexibility of products of affine varieties*, `arXiv:2612.15476` (`Algebraic Geometry (math.AG)`)
- **Contribution:** [#26305 — `contributions/2026-12-10_affine_products_flexibility/NOTE.md`](../contributions/2026-12-10_affine_products_flexibility/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29291` | **Verifier SHA-256:** `e187f583e7ca071e1680d1ca16fd56ef0156f9ae8a00f15fb37d6da3e7a11057`
- **Verification:** **CLEAN PASS** — `python -W error verify_affine_products_flexibility.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AffineProductsFlexibility.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact algebraic-geometry suites confirming SAut orbit partition sums 1 + 2^k, product codimension bounds, and Danielewski rational solutions
- Formalized 20 Init-only Lean 4.36.0 theorems including orbit_count_includes_open_complement, product_variety_dim_even, and rigid_locus_codim_bound (ALL_ZERO_BAD)

# Flexibility of products of affine varieties (`arXiv:2612.15476`)

- **Cycle:** `#3370` | **Contrib:** `#26305` | **Sweep:** `#29386`
- **Opportunity ID:** `OPP-2026-12-10-29291`
- **Domain:** `Algebraic Geometry (math.AG)`
- **Python Verifier (`-W error`):** [`verify_affine_products_flexibility.py`](./verify_affine_products_flexibility.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e187f583e7ca071e1680d1ca16fd56ef0156f9ae8a00f15fb37d6da3e7a11057`
- **Lean 4.36.0 Module:** [`AffineProductsFlexibility.lean`](./AffineProductsFlexibility.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies SAut(Y) orbit count 2^k + 1 on products of Danielewski surfaces (cor:powerorbits), codimension non-flexible locus bounds on X x Y (cor:bound), and explicit integer rational points on D_m.

- Verified 3 exact algebraic-geometry suites confirming SAut orbit partition sums 1 + 2^k, product codimension bounds, and Danielewski rational solutions
- Formalized 20 Init-only Lean 4.36.0 theorems including orbit_count_includes_open_complement, product_variety_dim_even, and rigid_locus_codim_bound (ALL_ZERO_BAD)

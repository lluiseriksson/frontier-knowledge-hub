# Geometric class field theory and abelianized Nori fundamental gerbes (`arXiv:2612.09908`)

- **Cycle:** `#2781` | **Contrib:** `#22801` | **Sweep:** `#25237`
- **Opportunity ID:** `OPP-2026-12-09-25142`
- **Domain:** `Algebraic Geometry & Arithmetic, Geometric Class Field Theory & Nori Gerbes (math.AG, math.NT)`
- **Python Verifier (`-W error`):** [`verify_geometric_cft_nori.py`](./verify_geometric_cft_nori.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6a79325e2ed39239427b10d6d0553d4c9224890c9637436b59bb9e61f618a104`
- **Lean 4.36.0 Module:** [`lean/GeometricCFTNori.lean`](./lean/GeometricCFTNori.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Weil-restriction sequences (0 -> G_m(F_p) -> Res -> Q -> 0) over p=3,5,7,11, all 625 F_5[sqrt(2)] norm products, and Picard degree-0 additivity.

- Verified 3 exact finite-field/divisor suites across F_{p^2}/F_p Frobenius quotients (p=3,5,7,11), all 625 pairs of F_5[sqrt(2)] norm multiplicativity, and principal divisors
- Formalized 20 Init-only Lean 4.36.0 theorems including weil_gm_exact_seq_order, frobNorm_mul, and divDeg3_kernel_closed (ALL_ZERO_BAD)

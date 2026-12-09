# Multiplicative decomposition theorem via deformation quantizations (`arXiv:2612.10076`)

- **Cycle:** `#2707` | **Contrib:** `#22312` | **Sweep:** `#24718`
- **Opportunity ID:** `OPP-2026-12-09-24623`
- **Domain:** `Algebraic Geometry, Perverse Filtrations & Deformation Quantization (math.AG)`
- **Python Verifier (`-W error`):** [`verify_multiplicative_decomp.py`](./verify_multiplicative_decomp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e974927bff03c2b0866c19668d21f328262f6caef349ebb1733890e994595c11`
- **Lean 4.36.0 Module:** [`lean/MultiplicativeDecompositionQuant.lean`](./lean/MultiplicativeDecompositionQuant.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bigraded cup-product algebra, perverse truncation shift (i+dimB)+(j+dimB)-dimB = (i+j)+dimB, and Hitchin dual involution.

- Verified 3 exact-Z suites over 256 bigraded cup pairs, 180 perverse shifts, and multiplicative filtered Betti polynomial rings
- Formalized 20 Init-only Lean 4.36.0 theorems including truncShift_mul_formula, perverse_filtration_mul, and dualPerversity_involution (ALL_ZERO_BAD)

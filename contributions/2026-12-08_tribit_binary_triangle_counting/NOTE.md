# TriBIT: Triangle Counting Using Binary Tensor Core Operations (`arXiv:2612.11591`)

- **Cycle:** `#2064` | **Contrib:** `#18575` | **Sweep:** `#20071`
- **Opportunity ID:** `OPP-2026-12-08-20101`
- **Domain:** `GPU Binary Tensor Core Graph Algorithms (cs.DC)`
- **Python Verifier (`-W error`):** [`verify_tribit_binary_triangle_counting.py`](./verify_tribit_binary_triangle_counting.py) — `CHECKS=10`, `OVERALL: ALL PASS`, `CERT_SHA256=8d1286b54cc68a89f1424b98aeafaad782bd8f426a2aea5bbd06a0a513e3d441`
- **Lean 4.36.0 Module:** [`lean/TribitBinaryTriangleCounting.lean`](./lean/TribitBinaryTriangleCounting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 6-fold adjacency trace triangle counting (1/6)sum a_ij a_jk a_ik == sum_{i<j<k} a_ij a_jk a_ik and 32-bit TCU upper-tile dot-product equivalence.

- Verified 10 exact integer complete-graph K_n (n=1..9) and n=64 sparse tiled 32-bit binary tensor-core triangle counts
- Formalized 20 Init-only Lean 4.36.0 theorems including sixFold_div_six, knTriangles_five, and dot32UpperStart_le_block (ALL_ZERO_BAD)

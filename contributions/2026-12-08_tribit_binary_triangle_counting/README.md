# Cycle #2064 — TriBIT Tensor-Core Symmetric Triangle Counting & 32-Bit Tiled Partitioning (`arXiv:2612.11591`)

- **Paper:** Sixte Oriol Llenas Segura, Marc Casas, *TriBIT: Triangle Counting Using Binary Tensor Core Operations*, [`arXiv:2612.11591`](https://arxiv.org/abs/2612.11591) (`cs.DC`).
- **Verification scripts:**
  - Zero-float exact integer/rational verifier: [`verify_tribit_binary_triangle_counting.py`](./verify_tribit_binary_triangle_counting.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/TribitBinaryTriangleCounting.lean`](./lean/TribitBinaryTriangleCounting.lean)

## Verified Core Results
1. **Six-Fold Triangle Trace Identity (`eq:tc`, `eq:tribit_simple`):** Exact verification that `1/6 * sum_{i,j,k} a_ij a_jk a_ik == sum_{i<j<k} a_ij a_jk a_ik == (1/6) Tr(A^3)` across complete graphs `K_n`, cyclic graphs `C_n`, and pseudo-random symmetric zero-diagonal graphs.
2. **32-Bit Binary Tensor-Core Tiled Dot-Product Equivalence (`eq:batched`):** Exact check that summing row-chunk / column-chunk binary dot products across `floor(i/32) <= j < N/32` with `k >= 32*j` agrees identically with ordered triangle summation over `64`-vertex tiled adjacency matrices.

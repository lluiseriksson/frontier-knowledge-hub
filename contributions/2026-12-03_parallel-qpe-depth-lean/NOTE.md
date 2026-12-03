# Parallel quantum phase estimation for non-eigenstate input states: Constructive Lean 4 Universal P-Copy Coherent Circuit-Depth Strict Compression Preserving Total Query Budget Q = P*D

- **Original Paper:** Ryosuke Kimura, Kosuke Mitarai, [arXiv:2612.03449](https://arxiv.org/abs/2612.03449)
- **Date (UTC):** 2026-12-03T21:00:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5bb4e1cabd7c60dc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_parallel_qpe_depth.py`](src/verify_parallel_qpe_depth.py), [`lean/ParallelQpeDepth.lean`](lean/ParallelQpeDepth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ryosuke Kimura, Kosuke Mitarai ([arXiv:2612.03449](https://arxiv.org/abs/2612.03449), *Parallel quantum phase estimation for non-eigenstate input states*) parallelize quantum phase estimation across entangled copies of general non-eigenstate inputs, reducing circuit depth without extra queries.

## Our Verified Contribution

1. **Universal P-Copy Coherent Circuit-Depth Strict Compression Preserving Total Query Budget Q = P*D (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Query-Budget Conservation & Spectral Overlap Audit (Python `0/0/0`, `5bb4e1cabd7c60dc`):** exact-Q/integer verification.

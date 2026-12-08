# Sweep #20071 — TriBIT: Triangle Counting Using Binary Tensor Core Operations (`arXiv:2612.11591`, Cycle #2064)

- **Date:** 2026-12-08
- **Paper:** *TriBIT: Triangle Counting Using Binary Tensor Core Operations*, `arXiv:2612.11591` (`GPU Binary Tensor Core Graph Algorithms (cs.DC)`)
- **Contribution:** [#18575 — `contributions/2026-12-08_tribit_binary_triangle_counting/NOTE.md`](../contributions/2026-12-08_tribit_binary_triangle_counting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20101` | **Verifier SHA-256:** `8d1286b54cc68a89f1424b98aeafaad782bd8f426a2aea5bbd06a0a513e3d441`
- **Verification:** **CLEAN PASS** — `python -W error verify_tribit_binary_triangle_counting.py` -> `CHECKS=10`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TribitBinaryTriangleCounting.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 10 exact integer complete-graph K_n (n=1..9) and n=64 sparse tiled 32-bit binary tensor-core triangle counts
- Formalized 20 Init-only Lean 4.36.0 theorems including sixFold_div_six, knTriangles_five, and dot32UpperStart_le_block (ALL_ZERO_BAD)

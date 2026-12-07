# Sweep #17190 — Quiver Stencil Monoidal Products (`arXiv:2612.06895`, Cycle #1408)

- **Date:** 2026-12-07
- **Paper:** *Stencil products of quivers and actions of l-complexes*, `arXiv:2612.06895` (`math.QA, math.CT, math.RT`)
- **Contribution:** [#16078 — `contributions/2026-12-07_quiver_stencil_products/NOTE.md`](../contributions/2026-12-07_quiver_stencil_products/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17220` | **Lemma ID:** `LEM-2026-12-07-333316767`
- **Verification:** **CLEAN PASS** — verify_quiver_stencil_products.py verified End(U)={id} counts, box/incidence/loop product multiplicities, P_2 non-associativity (4!=1, 4!=3), and internal Hom counts (SHA-256 `3359f01c27e66a9f3f716f89520dfbb77f9d8eaaf3e970c7e17e372bff5b37d6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized associativity, commutativity, and Leibniz arrow-count associativity for the unit stencils (`empty`, `bullet`, `e`, `o`).
- Proved the exponential associativity obstruction `1 < 2^k` whenever `|U_1| = k >= 2` (ruling out path stencils `P_2`, etc.).
- Verified exact Hom cardinalities for `(Graph, tensor_e, e)` internal Hom `[G, H]` and exponential base rule `ihomVerts (a + b) hv = ihomVerts a hv * ihomVerts b hv`.

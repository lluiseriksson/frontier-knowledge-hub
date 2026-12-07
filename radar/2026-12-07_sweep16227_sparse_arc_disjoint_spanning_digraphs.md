# Sweep #16227 — Sparse Arc-Disjoint Spanning Strong Subdigraphs (`arXiv:2612.07611`, Cycle #1335)

- **Date:** 2026-12-07
- **Paper:** *Sparse arc-disjoint spanning strong subdigraphs in dense digraphs*, `arXiv:2612.07611` (`math.CO`)
- **Contribution:** [#15180 — `contributions/2026-12-07_sparse_arc_disjoint_spanning_digraphs/NOTE.md`](../contributions/2026-12-07_sparse_arc_disjoint_spanning_digraphs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16257` | **Lemma ID:** `LEM-2026-12-07-333316694`
- **Verification:** **CLEAN PASS** — 1454/1454 exact digraph flow, connectivity, and budget hierarchy checks pass (SHA-256 `68d0d6a4d88bfd3b3a2b36ca49bb2df14ed084e29fd767a89eb1468d560c5eba`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified circulant dense digraphs and tournaments (T_5, T_7, O_9, K_9^*, D_8, K_11^*) satisfying lambda(D) >= k, delta(D) >= n-ell-1, delta^0(D) >= 2k+ell with k arc-disjoint spanning strong subdigraphs within |A(H_i)| <= n+8k+2ell-10.
- Verified exact non-Hamiltonian sparse strong witness on D_6 combining shift-2 triangles + (0,3),(3,0) bridge (8 arcs <= 12).
- Verified strict improvement of Zhou-Bang-Jensen-Gao (kn + 8k^2 + 2kell - 10k) over Kang (kn + 670kell + 670k^2) and BJHY (kn + 136k^2 at ell=0) across 1,447 regimes.

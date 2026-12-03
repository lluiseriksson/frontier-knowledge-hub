# Triangles and Colorings of Odd-Order 4-Critical Planar Graphs: Zero-Axiom [] Lean 4 Odd-Cycle Non-2-Colorability, Sharp n - 3 Nullity & Fano-Plane Threshold

- **Original Paper:** Zhou Guofei, [arXiv:2612.03579](https://arxiv.org/abs/2612.03579)
- **Date (UTC):** 2026-12-03T04:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0aa9b7dc42cd36ec`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_4critical_planar_triangles.py`](src/verify_4critical_planar_triangles.py), [`lean/FourCriticalPlanarTriangles.lean`](lean/FourCriticalPlanarTriangles.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhou Guofei ([arXiv:2612.03579](https://arxiv.org/abs/2612.03579), *Triangles and colorings of odd-order 4-critical planar graphs*) proves that every 4-critical planar graph of odd order `n >= 7` has at most `n - 3` triangles (sharp at every odd `n >= 7`), showing that the binary triangle-vertex kernel has nullity `d = n - t >= 3` with Fano-plane (`7`-point) indexing of 3-coloring classes at `d = 3`.

## Our Verified Contribution

1. **Zero-Axiom `[]` All-`k` Odd-Cycle Non-2-Colorability, Guofei `d = n - t >= 3` Fano Threshold & Sharp `n = 7, 9` Invariants (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** all-`k` proof that NO odd cycle `C_{2k+1}` admits a proper 2-coloring `col : Nat -> Bool` (directly certifying why odd wheels `W_{2k+1}` have `chi = 4`); (b) Guofei's sharp bound `t <= n - 3` (`n >= 7`) forces binary triangle-vertex kernel nullity `d = n - t >= 3`, yielding `2^3 - 1 = 7` Fano points at equality; and (c) exact invariants of sharp odd-order 4-critical planar graphs at `n = 7` (`Hajos(K_4, K_4)`, `t = 4 = n - 3`) and `n = 9` (`Hajos(K_4, W_5)`, `t = 6 = n - 3`) vs even-order odd wheels.
2. **Exact Backtracking 4-Criticality & Triangle-Sharpness Audit (`W_3..W_9`, `n = 7`, `n = 9`) (Python `0/0/0`):** Exhaustively checks `chi == 4` AND 3-colorability of EVERY single edge-deleted subgraph on `W_3, W_5, W_7, W_9`, `n = 7` (`11` edges, `t = 4`), and `n = 9` (`15` edges, `t = 6`).

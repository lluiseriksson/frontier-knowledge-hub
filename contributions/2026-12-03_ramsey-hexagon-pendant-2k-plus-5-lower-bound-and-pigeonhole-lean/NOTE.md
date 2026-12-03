# Ramsey Number R(C_6^k) = 2k + 5 (Even k >= 4): Constructive Lean 4 Universal Lower-Bound 2-Coloring Obstructions (K_{k+2} U K_{k+2} / K_{k+2,k+2}) & Pigeonhole Threshold

- **Original Paper:** Om Shah, [arXiv:2612.03131](https://arxiv.org/abs/2612.03131)
- **Date (UTC):** 2026-12-03T05:43:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`272bf83f27887156`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_ramsey_hexagon_pendant.py`](src/verify_ramsey_hexagon_pendant.py), [`lean/RamseyHexagonPendant.lean`](lean/RamseyHexagonPendant.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Om Shah ([arXiv:2612.03131](https://arxiv.org/abs/2612.03131), *The Ramsey number of a hexagon with `k` pendant edges at one vertex is `2k + 5` for even `k >= 4`*) resolves the conjecture of Low and Kapbasov by proving `R(C_6^k) = 2k + 5` for every even `k >= 4` (tightening `2k + 5 <= R(C_6^k) <= 2k + 6`).

## Our Verified Contribution

1. **Universal All-`k >= 1` Lower-Bound Obstructions `R(C_6^k) >= 2k + 5` & `N = 2k + 5` Pigeonhole Degree Threshold (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for EVERY `k : Nat`: (a) Red degree obstruction on `K_{2k + 4}` (`Red = K_{k + 2} U K_{k + 2}` has max degree `k + 1 < k + 2 = Delta(C_6^k)`); (b) Blue bipartition obstruction (`Blue = K_{k + 2, k + 2}` has max part `k + 2 < k + 3`, whereas `C_6^k` is connected bipartite with parts `(3, k + 3)`); and (c) at `N = 2k + 5`, `deg_R + deg_B = 2k + 4` forces `deg_R >= k + 2` or `deg_B >= k + 2` at EVERY vertex.
2. **Explicit `K_{2k + 4}` 2-Coloring & `C_6^k` Bipartition Audit (`k = 1..25`) (Python `0/0/0`):** Constructs `C_6^k` and the explicit `K_{2k + 4}` 2-coloring for all `k = 1..25`, verifying exact bipartitions `(3, k + 3)`, `Delta = k + 2`, red/blue obstructions, and `N = 2k + 5` Pigeonhole for even `k = 4..50`.

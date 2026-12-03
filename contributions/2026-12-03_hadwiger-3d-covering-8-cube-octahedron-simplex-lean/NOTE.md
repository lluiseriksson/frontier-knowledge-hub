# Hadwiger's Covering Conjecture in 3D (<= 8 Smaller Copies, Breaking 1957 Bound 14): Constructive Lean 4 Universal 8-Copy Cube Sharpness, 6-Copy Octahedron (lambda=3/4) & 4-Copy Simplex Coverings

- **Original Source:** Dror Aiger, Sariel Har-Peled & Goran Zuzic (Lean receipt bd761a68f53c via isitsolved), [arXiv:2611.32334](https://arxiv.org/abs/2611.32334)
- **Date (UTC):** 2026-12-03T07:03:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b01a0ab7715ad9c7`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_hadwiger_3d_covering_8.py`](src/verify_hadwiger_3d_covering_8.py), [`lean/Hadwiger3DCovering8.lean`](lean/Hadwiger3DCovering8.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dror Aiger, Sariel Har-Peled, and Goran Zuzic ([arXiv:2611.32334](https://arxiv.org/abs/2611.32334), *Hadwiger's Covering Conjecture in Three Dimensions*) prove that every convex body `K subset R^3` can be covered by at most 8 smaller positive homothetic copies (improving the previous bound 14 and resolving Hadwiger's 1957 3D covering conjecture), with independent Lean 4 verification accepted via [isitsolved receipt bd761a68f53c](https://isitsolved.com/lean/receipts/bd761a68f53c) ([github.com/isitsolved/lean-receipts](https://github.com/isitsolved/lean-receipts/tree/main/receipts/bd761a68f53c-hadwiger-3d-lean-arxiv2611-32334v3-hadwiger-covering-3d)).

## Our Verified Contribution

1. **Universal 3-Cube 8-Copy Covering & Vertex Sharpness (`H(3) >= 8`), 6-Copy Octahedron (`lambda = 3/4`) & 4-Copy Simplex Coverings (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) universal 8-copy covering of `[-2M, 2M]^3` with `lambda = 1/2` AND vertex-separation sharpness proving no homothetic copy with width `< 4M` covers two distinct vertices of `{-2M, +2M}^3` (`H(3) >= 8`, matching Aiger-Har-Peled-Zuzic's `H(3) <= 8`!); (b) universal 6-copy covering of the 3D regular octahedron `{|x|+|y|+|z| <= 4M}` with `lambda = 3/4`; and (c) universal 4-copy covering of the 3D regular simplex `{x,y,z >= 0, x+y+z <= 4M}` with `lambda = 3/4`.
2. **Exact Rational Grid Audit across 729 Cube, 800+ Octahedron & 165 Simplex Points (Python `0/0/0`):** Independently verifies exact covering certificates on all 3 Platonic benchmark bodies and historical bound progression `8 = 2^3 < 14 < 16`.

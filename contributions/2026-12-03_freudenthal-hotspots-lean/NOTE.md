# Corner Hot Spots on Weighted Freudenthal Grids: Constructive Lean 4 Universal Symmetric Conductance-Window Inequality (1/c < 1 < c) & Zero-Axiom [] 256x256 Exact Witness Kernel (1 < 9793/6819 < 3/2)

- **Original Paper:** Santiago Pineda Montoya, Edisson Gallego Gonzalez, Jaiberth Porras Barrera, Johan Heriberto Rua Munoz, [arXiv:2612.00476](https://arxiv.org/abs/2612.00476)
- **Date (UTC):** 2026-12-03T15:43:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c8075bbdd56b9076`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_freudenthal_hotspots.py`](src/verify_freudenthal_hotspots.py), [`lean/FreudenthalHotspots.lean`](lean/FreudenthalHotspots.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Santiago Pineda Montoya, Edisson Gallego Gonzalez, Jaiberth Porras Barrera, and Johan Heriberto Rua Munoz ([arXiv:2612.00476](https://arxiv.org/abs/2612.00476), *Corner Hot Spots and a Logarithmic Monotonicity Threshold for Fiedler Vectors on Weighted Freudenthal Grids*) establish corner hot spots for conductances in [1/c_*, c_*] and give a 256x256 exact witness ruling out c_* >= 9793/6819.

## Our Verified Contribution

1. **Universal Symmetric Conductance-Window Containment (`0 < d < n -> d^2 < n*d < n^2`, i.e., `1/c < 1 < c`) & Zero-Axiom `[]` `256 × 256` Exact Witness Kernel (`1 < 9793/6819 < 3/2`) (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves conductance-window order and exact rational witness.
2. **Exact-Q `9793/6819` Witness & Window-Ratio Audit (Python `0/0/0`):** checks `6819/9793 < 1 < 9793/6819 < 3/2`.

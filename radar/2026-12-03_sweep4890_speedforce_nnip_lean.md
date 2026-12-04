# Sweep #4890 — SpeedForce: Hardware-Aligned Message Passing for Neural Network Interatomic Potentials: Constructive Lean 4 Universal Warp-Aligned Padding Bound proving that padding `nEdges` neighbor messages up to `nAligned = nEdges + nPad` with `nPad < warp` guarantees `nEdges <= nAligned ∧ nAligned < nEdges + warp` (`arXiv:2612.04770`)

- **Date (UTC):** 2026-12-04T18:59:07Z
- **Original author(s):** Matthew Raffel, Alex Mote, Aaron Goyal, Lizhong Chen ([arXiv:2612.04770](https://arxiv.org/abs/2612.04770))
- **Contribution:** `contributions/2026-12-04_speedforce-nnip-lean` (#4744)
- **Verification:** Python `0/0/0` (`31181c552ff535c5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Warp-Aligned Padding Bound proving that padding `nEdges` neighbor messages up to `nAligned = nEdges + nPad` with `nPad < warp` guarantees `nEdges <= nAligned ∧ nAligned < nEdges + warp` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SpeedForce Hardware-Aligned NNIP Message-Passing Warp-Tile Padding Bound) (`0/0/0`):** exact arithmetic audit (`31181c552ff535c5`).

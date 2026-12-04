# SpeedForce: Hardware-Aligned Message Passing for Neural Network Interatomic Potentials: Constructive Lean 4 Universal Warp-Aligned Padding Bound proving that padding `nEdges` neighbor messages up to `nAligned = nEdges + nPad` with `nPad < warp` guarantees `nEdges <= nAligned ∧ nAligned < nEdges + warp`

- **Original Paper:** Matthew Raffel, Alex Mote, Aaron Goyal, Lizhong Chen, [arXiv:2612.04770](https://arxiv.org/abs/2612.04770)
- **Date (UTC):** 2026-12-04T18:59:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`31181c552ff535c5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_speedforce_nnip.py`](src/verify_speedforce_nnip.py), [`lean/SpeedforceNnip.lean`](lean/SpeedforceNnip.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matthew Raffel, Alex Mote, Aaron Goyal, Lizhong Chen ([arXiv:2612.04770](https://arxiv.org/abs/2612.04770), *SpeedForce: Hardware-Aligned Message Passing for Neural Network Interatomic Potentials*) study SpeedForce: Hardware-Aligned Message Passing for Neural Network Interatomic Potentials.

## Our Verified Contribution

1. **Universal Warp-Aligned Padding Bound proving that padding `nEdges` neighbor messages up to `nAligned = nEdges + nPad` with `nPad < warp` guarantees `nEdges <= nAligned ∧ nAligned < nEdges + warp` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SpeedForce Hardware-Aligned NNIP Message-Passing Warp-Tile Padding Bound) (Python `0/0/0`, `31181c552ff535c5`):** exact-Q/integer verification.

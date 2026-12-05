# Sweep #6087 — On the Complexity of Minimal CNOT Circuit Synthesis: Constructive Lean 4 Universal Split Conservation proving surviving CNOT entangling stages `gMin` and eliminated redundant permutations `1 <= gRed` summing to `gMin + gRed = gTot` satisfies `gMin < nTot` and `nTot - gMin = gRed` (`arXiv:2611.40889`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Chaoyang Qin, Jialiang Tang, Xiaohan Shan et al. ([arXiv:2611.40889](https://arxiv.org/abs/2611.40889))
- **Contribution:** `contributions/2026-12-04_min-cnot-synth-lean` (#5874)
- **Verification:** Python `0/0/0` (`5c37ae8dc7b048b4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Split Conservation proving surviving CNOT entangling stages `gMin` and eliminated redundant permutations `1 <= gRed` summing to `gMin + gRed = gTot` satisfies `gMin < nTot` and `nTot - gMin = gRed` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Minimal CNOT Circuit-Synthesis Logical-Rank vs Gate-Depth Split) (`0/0/0`):** exact arithmetic audit (`5c37ae8dc7b048b4`).

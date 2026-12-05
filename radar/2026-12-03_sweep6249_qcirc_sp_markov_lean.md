# Sweep #6249 — Exploiting system geometry and spatial Markovianity to simulate quantum circuits: Constructive Lean 4 Universal Local-Patch Partition proving factoring an `nTot`-qubit circuit into local Markovian neighborhoods of width `1 <= kLoc < nTot` strictly shrinks per-patch qubit width (`1 <= nTot - kLoc ∧ nTot - kLoc < nTot`) with exact conservation `kLoc + (nTot - kLoc) = nTot`. (`arXiv:2612.06180`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Manuel S. Rudolph, Zoë Holmes ([arXiv:2612.06180](https://arxiv.org/abs/2612.06180))
- **Contribution:** `contributions/2026-12-04_qcirc-sp-markov-lean` (#6036)
- **Verification:** Python `0/0/0` (`556b2289a8bbe3b1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Local-Patch Partition proving factoring an `nTot`-qubit circuit into local Markovian neighborhoods of width `1 <= kLoc < nTot` strictly shrinks per-patch qubit width (`1 <= nTot - kLoc ∧ nTot - kLoc < nTot`) with exact conservation `kLoc + (nTot - kLoc) = nTot`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Spatial-Markovian Quantum Circuit Local-Patch Dimension Advantage) (`0/0/0`):** exact arithmetic audit (`556b2289a8bbe3b1`).

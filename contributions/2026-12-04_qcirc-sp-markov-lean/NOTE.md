# Exploiting system geometry and spatial Markovianity to simulate quantum circuits: Constructive Lean 4 Universal Local-Patch Partition proving factoring an `nTot`-qubit circuit into local Markovian neighborhoods of width `1 <= kLoc < nTot` strictly shrinks per-patch qubit width (`1 <= nTot - kLoc ∧ nTot - kLoc < nTot`) with exact conservation `kLoc + (nTot - kLoc) = nTot`.

- **Original Paper:** Manuel S. Rudolph, Zoë Holmes, [arXiv:2612.06180](https://arxiv.org/abs/2612.06180)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`556b2289a8bbe3b1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qcirc_sp_markov.py`](src/verify_qcirc_sp_markov.py), [`lean/QcircSpMarkov.lean`](lean/QcircSpMarkov.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Manuel S. Rudolph, Zoë Holmes ([arXiv:2612.06180](https://arxiv.org/abs/2612.06180), *Exploiting system geometry and spatial Markovianity to simulate quantum circuits*) study Exploiting system geometry and spatial Markovianity to simulate quantum circuits.

## Our Verified Contribution

1. **Universal Local-Patch Partition proving factoring an `nTot`-qubit circuit into local Markovian neighborhoods of width `1 <= kLoc < nTot` strictly shrinks per-patch qubit width (`1 <= nTot - kLoc ∧ nTot - kLoc < nTot`) with exact conservation `kLoc + (nTot - kLoc) = nTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spatial-Markovian Quantum Circuit Local-Patch Dimension Advantage) (Python `0/0/0`, `556b2289a8bbe3b1`):** exact-Q/integer verification.

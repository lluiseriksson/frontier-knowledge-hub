# Constrained rethermalization: analytical results for the XX-model: Constructive Lean 4 Universal Conserved-Sz Sector Partition proving `nUp <= nSites` up-spins and `nSites - nUp` down-spins conserve total spin chain length `nUp + (nSites - nUp) = nSites`, reaching full polarization iff `nSites - nUp = 0`.

- **Original Paper:** Leon Stegelmann, Peter Reimann, [arXiv:2612.06037](https://arxiv.org/abs/2612.06037)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c8803e46bb28a8e1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_xx_constr_reth.py`](src/verify_xx_constr_reth.py), [`lean/XxConstrReth.lean`](lean/XxConstrReth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Leon Stegelmann, Peter Reimann ([arXiv:2612.06037](https://arxiv.org/abs/2612.06037), *Constrained rethermalization: analytical results for the XX-model*) study Constrained rethermalization: analytical results for the XX-model.

## Our Verified Contribution

1. **Universal Conserved-Sz Sector Partition proving `nUp <= nSites` up-spins and `nSites - nUp` down-spins conserve total spin chain length `nUp + (nSites - nUp) = nSites`, reaching full polarization iff `nSites - nUp = 0`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (XX-Model Constrained Rethermalization Magnetization-Sector Conservation) (Python `0/0/0`, `c8803e46bb28a8e1`):** exact-Q/integer verification.

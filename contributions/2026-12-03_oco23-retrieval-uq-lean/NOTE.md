# Simulation-based uncertainty quantification implementation for the Orbiting Carbon Observatory-2/3 missions: Constructive Lean 4 Universal Rodgers linear retrieval error decomposition proving `d * xHat - d * x = (d - a) * (xa - x) + d * ge` (smoothing bias + noise error) and exact zero-error limit at `a = d, ge = 0`

- **Original Paper:** Jonathan Hobbs, Amy Braverman, Joaquim Teixeira, Otto Lamminpää, Matthew Shen, [arXiv:2612.01404](https://arxiv.org/abs/2612.01404)
- **Date (UTC):** 2026-12-04T02:34:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a33332e6ea502971`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_oco23_retrieval_uq.py`](src/verify_oco23_retrieval_uq.py), [`lean/Oco23RetrievalUq.lean`](lean/Oco23RetrievalUq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jonathan Hobbs, Amy Braverman, Joaquim Teixeira, Otto Lamminpää, Matthew Shen ([arXiv:2612.01404](https://arxiv.org/abs/2612.01404), *Simulation-based uncertainty quantification implementation for the Orbiting Carbon Observatory-2/3 missions*) study Simulation-based uncertainty quantification implementation for the Orbiting Carbon Observatory-2/3 missions.

## Our Verified Contribution

1. **Universal Rodgers linear retrieval error decomposition proving `d * xHat - d * x = (d - a) * (xa - x) + d * ge` (smoothing bias + noise error) and exact zero-error limit at `a = d, ge = 0` (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (OCO-2/3 Remote-Sensing Linear Retrieval Error Decomposition) (Python `0/0/0`, `a33332e6ea502971`):** exact-Q/integer verification.

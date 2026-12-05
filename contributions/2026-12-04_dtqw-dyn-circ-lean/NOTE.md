# Realization of Discrete-Time Quantum Walks via Dynamic Circuits: Constructive Lean 4 Universal 1D DTQW Light-Cone Cardinality proving after `1 <= tStep` coin-shift steps from the origin, reachable lattice positions `[-tStep, +tStep]` have odd cardinality `(2 * tStep + 1) % 2 = 1` strictly exceeding `tStep` (`tStep < 2 * tStep + 1`).

- **Original Paper:** Wei-Ting Wang, Ching-Ray Chang, [arXiv:2612.05627](https://arxiv.org/abs/2612.05627)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a3118a17a4768b84`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dtqw_dyn_circ.py`](src/verify_dtqw_dyn_circ.py), [`lean/DtqwDynCirc.lean`](lean/DtqwDynCirc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wei-Ting Wang, Ching-Ray Chang ([arXiv:2612.05627](https://arxiv.org/abs/2612.05627), *Realization of Discrete-Time Quantum Walks via Dynamic Circuits*) study Realization of Discrete-Time Quantum Walks via Dynamic Circuits.

## Our Verified Contribution

1. **Universal 1D DTQW Light-Cone Cardinality proving after `1 <= tStep` coin-shift steps from the origin, reachable lattice positions `[-tStep, +tStep]` have odd cardinality `(2 * tStep + 1) % 2 = 1` strictly exceeding `tStep` (`tStep < 2 * tStep + 1`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Discrete-Time Quantum Walk Ballistic Light-Cone Position Count) (Python `0/0/0`, `a3118a17a4768b84`):** exact-Q/integer verification.

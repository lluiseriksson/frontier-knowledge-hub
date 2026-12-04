# Mapping of Binary Cellular Automata to Synchronous Update Dynamics of Ising Models with Nonlinear Feedback: Constructive Lean 4 Universal Boolean-to-Ising spin involution proving every binary cell state `b ∈ {0, 1}` maps via `s = 2 * b - 1` onto a unit Ising spin `s * s = 1` with exact inverse `(s + 1) / 2 = b`

- **Original Paper:** Zi-Heng Zhu, Yu Chen, [arXiv:2612.00966](https://arxiv.org/abs/2612.00966)
- **Date (UTC):** 2026-12-04T07:17:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b9359ca0d5c0af8e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ca_ising_sync_map.py`](src/verify_ca_ising_sync_map.py), [`lean/CaIsingSyncMap.lean`](lean/CaIsingSyncMap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zi-Heng Zhu, Yu Chen ([arXiv:2612.00966](https://arxiv.org/abs/2612.00966), *Mapping of Binary Cellular Automata to Synchronous Update Dynamics of Ising Models with Nonlinear Feedback*) study Mapping of Binary Cellular Automata to Synchronous Update Dynamics of Ising Models with Nonlinear Feedback.

## Our Verified Contribution

1. **Universal Boolean-to-Ising spin involution proving every binary cell state `b ∈ {0, 1}` maps via `s = 2 * b - 1` onto a unit Ising spin `s * s = 1` with exact inverse `(s + 1) / 2 = b` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Binary Cellular-Automaton to Synchronous Ising-Spin Bijection) (Python `0/0/0`, `b9359ca0d5c0af8e`):** exact-Q/integer verification.

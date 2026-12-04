# Improved Wire Lower Bounds for Constant-Depth Threshold Circuits Computing Parity: Constructive Lean 4 Universal Superlinear Wire-Lower-Bound Dominance proving any wire lower bound `n * s <= w` with `n >= 1` and superlinear factor `s >= 2` strictly exceeds input arity `n < w`

- **Original Paper:** Hanchao Zhou, Jialei Li, [arXiv:2612.00239](https://arxiv.org/abs/2612.00239)
- **Date (UTC):** 2026-12-04T12:06:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8637370d4a1a626c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tc0_parity_wire.py`](src/verify_tc0_parity_wire.py), [`lean/Tc0ParityWire.lean`](lean/Tc0ParityWire.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hanchao Zhou, Jialei Li ([arXiv:2612.00239](https://arxiv.org/abs/2612.00239), *Improved Wire Lower Bounds for Constant-Depth Threshold Circuits Computing Parity*) study Improved Wire Lower Bounds for Constant-Depth Threshold Circuits Computing Parity.

## Our Verified Contribution

1. **Universal Superlinear Wire-Lower-Bound Dominance proving any wire lower bound `n * s <= w` with `n >= 1` and superlinear factor `s >= 2` strictly exceeds input arity `n < w` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Constant-Depth Threshold Circuit Parity Wire Lower Bound) (Python `0/0/0`, `8637370d4a1a626c`):** exact-Q/integer verification.

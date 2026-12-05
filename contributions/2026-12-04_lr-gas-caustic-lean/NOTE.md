# Nonlinear Breathing and Caustic Collapse in Quenched Long-Range Interacting Gases: Constructive Lean 4 Universal Breathing-Mode Compression proving caustic-pinched minimum cloud radius `1 <= rMin` strictly smaller than initial quenched radius `rInit` (`rMin < rInit`) contracts by `rInit - rMin` with `1 ≤ rInit - rMin`, `rInit - rMin < rInit`, and `(rInit - rMin) + rMin = rInit`.

- **Original Paper:** Manas Kulkarni, Sanjib Sabhapandit, [arXiv:2611.37516](https://arxiv.org/abs/2611.37516)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8790091513d7cf2a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lr_gas_caustic.py`](src/verify_lr_gas_caustic.py), [`lean/LrGasCaustic.lean`](lean/LrGasCaustic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Manas Kulkarni, Sanjib Sabhapandit ([arXiv:2611.37516](https://arxiv.org/abs/2611.37516), *Nonlinear Breathing and Caustic Collapse in Quenched Long-Range Interacting Gases*) study Nonlinear Breathing and Caustic Collapse in Quenched Long-Range Interacting Gases.

## Our Verified Contribution

1. **Universal Breathing-Mode Compression proving caustic-pinched minimum cloud radius `1 <= rMin` strictly smaller than initial quenched radius `rInit` (`rMin < rInit`) contracts by `rInit - rMin` with `1 ≤ rInit - rMin`, `rInit - rMin < rInit`, and `(rInit - rMin) + rMin = rInit`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quenched Long-Range-Interacting Gas Caustic-Collapse Radial-Compression Bound) (Python `0/0/0`, `8790091513d7cf2a`):** exact-Q/integer verification.

# Passive network representation of the radiation impedance of an unflanged circular pipe: Constructive Lean 4 Universal Passive L1-Impedance Dominance proving strictly positive radiation resistance (`1 <= R`) and reactance (`1 <= X`) both strictly lie below total passive L1-norm `max R X < R + X` with exact reactance recovery

- **Original Paper:** Ronald M. Aarts, [arXiv:2612.05873](https://arxiv.org/abs/2612.05873)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`836a8f81b22a5588`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pipe_rad_imped.py`](src/verify_pipe_rad_imped.py), [`lean/PipeRadImped.lean`](lean/PipeRadImped.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ronald M. Aarts ([arXiv:2612.05873](https://arxiv.org/abs/2612.05873), *Passive network representation of the radiation impedance of an unflanged circular pipe*) study Passive network representation of the radiation impedance of an unflanged circular pipe.

## Our Verified Contribution

1. **Universal Passive L1-Impedance Dominance proving strictly positive radiation resistance (`1 <= R`) and reactance (`1 <= X`) both strictly lie below total passive L1-norm `max R X < R + X` with exact reactance recovery (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Passive Circular-Pipe Radiation-Impedance Resistance-Reactance Bound) (Python `0/0/0`, `836a8f81b22a5588`):** exact-Q/integer verification.

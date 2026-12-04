# Perceptive whole-body loco-manipulation in the wild: Constructive Lean 4 Universal coupled tracking-error bound proving a combined rough-terrain locomotion plus end-effector error certificate `eb + ee <= tol` guarantees both individual tracking errors stay within tolerance (`eb <= tol ∧ ee <= tol`)

- **Original Paper:** Aravind Elanjimattathil Vijayan, Emilio Palma, Andrei Cramariuc, Christian Gehring, Marco Hutter, [arXiv:2612.00607](https://arxiv.org/abs/2612.00607)
- **Date (UTC):** 2026-12-04T04:50:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5a1fe546436146fc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_percept_wb_locoman.py`](src/verify_percept_wb_locoman.py), [`lean/PerceptWbLocoman.lean`](lean/PerceptWbLocoman.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aravind Elanjimattathil Vijayan, Emilio Palma, Andrei Cramariuc, Christian Gehring, Marco Hutter ([arXiv:2612.00607](https://arxiv.org/abs/2612.00607), *Perceptive whole-body loco-manipulation in the wild*) study Perceptive whole-body loco-manipulation in the wild.

## Our Verified Contribution

1. **Universal coupled tracking-error bound proving a combined rough-terrain locomotion plus end-effector error certificate `eb + ee <= tol` guarantees both individual tracking errors stay within tolerance (`eb <= tol ∧ ee <= tol`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Perceptive Whole-Body Loco-Manipulation Joint Tracking-Error Envelope) (Python `0/0/0`, `5a1fe546436146fc`):** exact-Q/integer verification.

# Revisiting Machine Learning for Koopman Operator Methods: Constructive Lean 4 Universal Koopman Lifting Expansion proving observable dimension `dState < dLift` adds strictly positive nonlinear lift features `1 <= dLift - dState` with exact dimension sum `dState + (dLift - dState) = dLift`

- **Original Paper:** João Böger, Oskar Bohn Lassen, Niccolò Zagli, Simon Driscoll, Francisco Camara Pereira, [arXiv:2612.06148](https://arxiv.org/abs/2612.06148)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9ce032a25e596abd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ml_koopman_op.py`](src/verify_ml_koopman_op.py), [`lean/MlKoopmanOp.lean`](lean/MlKoopmanOp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

João Böger, Oskar Bohn Lassen, Niccolò Zagli, Simon Driscoll, Francisco Camara Pereira ([arXiv:2612.06148](https://arxiv.org/abs/2612.06148), *Revisiting Machine Learning for Koopman Operator Methods*) study Revisiting Machine Learning for Koopman Operator Methods.

## Our Verified Contribution

1. **Universal Koopman Lifting Expansion proving observable dimension `dState < dLift` adds strictly positive nonlinear lift features `1 <= dLift - dState` with exact dimension sum `dState + (dLift - dState) = dLift` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Koopman-Operator Observable-Lifting Dimension Conservation) (Python `0/0/0`, `9ce032a25e596abd`):** exact-Q/integer verification.

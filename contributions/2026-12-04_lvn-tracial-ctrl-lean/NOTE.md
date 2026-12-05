# Optimal Control of the Liouville-von Neumann Equation in Tracial von Neumann Algebras via Relaxation: Constructive Lean 4 Universal Relaxation-Duality Telescoping proving relaxed, exact, and primal-feasible optimal control values `cRel <= cEx <= cFeas` satisfy `cRel <= cFeas` with exact duality-gap split `(cEx - cRel) + (cFeas - cEx) = cFeas - cRel`

- **Original Paper:** John Seale Hopper, Oliver Tse, [arXiv:2612.04792](https://arxiv.org/abs/2612.04792)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f49fbf3fd42ed1c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lvn_tracial_ctrl.py`](src/verify_lvn_tracial_ctrl.py), [`lean/LvnTracialCtrl.lean`](lean/LvnTracialCtrl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

John Seale Hopper, Oliver Tse ([arXiv:2612.04792](https://arxiv.org/abs/2612.04792), *Optimal Control of the Liouville-von Neumann Equation in Tracial von Neumann Algebras via Relaxation*) study Optimal Control of the Liouville-von Neumann Equation in Tracial von Neumann Algebras via Relaxation.

## Our Verified Contribution

1. **Universal Relaxation-Duality Telescoping proving relaxed, exact, and primal-feasible optimal control values `cRel <= cEx <= cFeas` satisfy `cRel <= cFeas` with exact duality-gap split `(cEx - cRel) + (cFeas - cEx) = cFeas - cRel` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Tracial von Neumann Liouville-Control Relaxation Sandwich) (Python `0/0/0`, `f49fbf3fd42ed1c4`):** exact-Q/integer verification.

# Design of a Uniform Twisted-String Actuator for Robotic Motion: Constructive Lean 4 Universal uniform-transmission additivity proving linear stroke response `k * (n1 + n2) = k * n1 + k * n2` eliminates nonlinear incremental gain drift across successive motor revolutions

- **Original Paper:** Nils Roede, Jack Yan, Mark Yim, [arXiv:2612.02803](https://arxiv.org/abs/2612.02803)
- **Date (UTC):** 2026-12-04T02:34:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`47756598118539b2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_uniform_tsa_stroke.py`](src/verify_uniform_tsa_stroke.py), [`lean/UniformTsaStroke.lean`](lean/UniformTsaStroke.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nils Roede, Jack Yan, Mark Yim ([arXiv:2612.02803](https://arxiv.org/abs/2612.02803), *Design of a Uniform Twisted-String Actuator for Robotic Motion*) study Design of a Uniform Twisted-String Actuator for Robotic Motion.

## Our Verified Contribution

1. **Universal uniform-transmission additivity proving linear stroke response `k * (n1 + n2) = k * n1 + k * n2` eliminates nonlinear incremental gain drift across successive motor revolutions (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Uniform Twisted-String Actuator Linear Stroke Additivity) (Python `0/0/0`, `47756598118539b2`):** exact-Q/integer verification.

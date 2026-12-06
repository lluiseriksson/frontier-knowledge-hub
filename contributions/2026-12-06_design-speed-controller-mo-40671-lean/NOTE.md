# Design of PI speed controller of motor drive with hardware and software implementation constraints: Constructive Lean 4 Feedback Control Lyapunov-Energy Split

- **Original Paper:** Eleonora Brasili, Gianluca Ippoliti, Giuseppe Orlando et al., [arXiv:2611.40671](https://arxiv.org/abs/2611.40671)
- **Date (UTC):** 2026-12-06T08:39:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`faf83663cce81c39`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_design_speed_controller_mo_40671.py`](src/verify_design_speed_controller_mo_40671.py), [`lean/DesignSpeedControllerMo40671.lean`](lean/DesignSpeedControllerMo40671.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eleonora Brasili, Gianluca Ippoliti, Giuseppe Orlando et al. ([arXiv:2611.40671](https://arxiv.org/abs/2611.40671), *Design of PI speed controller of motor drive with hardware and software implementation constraints*) present results in eess.SY.

## Our Verified Contribution

1. **Universal Feedback Control Lyapunov-Energy Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `faf83663cce81c39`):** exact rational/integer verification.

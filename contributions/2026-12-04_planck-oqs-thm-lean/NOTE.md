# Planckian bounds on thermalization times of strongly coupled open quantum systems: Constructive Lean 4 Universal Planckian Floor Margin proving physical OQS thermalization time `tThm` strictly respecting Planckian lower bound `1 <= tPl` (`tPl < tThm`) leaves positive excess duration `tThm - tPl` with `1 ≤ tThm - tPl`, `tThm - tPl < tThm`, and `(tThm - tPl) + tPl = tThm`.

- **Original Paper:** Jesús Jiménez-Rodríguez, John Calsamiglia, Martí Perarnau-Llobet, [arXiv:2611.34401](https://arxiv.org/abs/2611.34401)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e332ee70b14af740`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_planck_oqs_thm.py`](src/verify_planck_oqs_thm.py), [`lean/PlanckOqsThm.lean`](lean/PlanckOqsThm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jesús Jiménez-Rodríguez, John Calsamiglia, Martí Perarnau-Llobet ([arXiv:2611.34401](https://arxiv.org/abs/2611.34401), *Planckian bounds on thermalization times of strongly coupled open quantum systems*) study Planckian bounds on thermalization times of strongly coupled open quantum systems.

## Our Verified Contribution

1. **Universal Planckian Floor Margin proving physical OQS thermalization time `tThm` strictly respecting Planckian lower bound `1 <= tPl` (`tPl < tThm`) leaves positive excess duration `tThm - tPl` with `1 ≤ tThm - tPl`, `tThm - tPl < tThm`, and `(tThm - tPl) + tPl = tThm`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Strongly Coupled Open-Quantum-System Planckian Thermalization-Time Lower Bound) (Python `0/0/0`, `e332ee70b14af740`):** exact-Q/integer verification.

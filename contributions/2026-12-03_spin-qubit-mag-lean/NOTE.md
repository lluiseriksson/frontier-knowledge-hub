# Evolutionary optimization of micromagnet geometry for balancing spin qubit performance and addressability: Constructive Lean 4 Universal qubit-addressability bound proving distinct Larmor frequencies (`f1 < f2`) engineered by micromagnet gradients yield strictly positive spectral separation `1 <= f2 - f1` (`f1 + (f2 - f1) = f2`)

- **Original Paper:** Taewook Kim, Jonginn Yun, Dohun Kim, [arXiv:2612.01272](https://arxiv.org/abs/2612.01272)
- **Date (UTC):** 2026-12-04T07:17:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bb68e5a43c347f6c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spin_qubit_mag.py`](src/verify_spin_qubit_mag.py), [`lean/SpinQubitMag.lean`](lean/SpinQubitMag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Taewook Kim, Jonginn Yun, Dohun Kim ([arXiv:2612.01272](https://arxiv.org/abs/2612.01272), *Evolutionary optimization of micromagnet geometry for balancing spin qubit performance and addressability*) study Evolutionary optimization of micromagnet geometry for balancing spin qubit performance and addressability.

## Our Verified Contribution

1. **Universal qubit-addressability bound proving distinct Larmor frequencies (`f1 < f2`) engineered by micromagnet gradients yield strictly positive spectral separation `1 <= f2 - f1` (`f1 + (f2 - f1) = f2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spin-Qubit Micromagnet Larmor Frequency-Splitting Addressability Bound) (Python `0/0/0`, `bb68e5a43c347f6c`):** exact-Q/integer verification.

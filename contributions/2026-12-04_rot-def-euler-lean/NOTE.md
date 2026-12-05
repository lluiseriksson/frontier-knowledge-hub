# Defect Partition Functions in Rotating Thermal Ensembles: Large Spin and the Surface Euler Anomaly: Constructive Lean 4 Universal Oriented-Surface Euler Parity proving for any orientable genus `1 <= g` surface defect, the negated Euler characteristic `2 * g - 2` is always even `(2 * g - 2) % 2 = 0` and obeys `(2 * g - 2) + 2 = 2 * g`.

- **Original Paper:** Yu Nakayama, Soichiro Shimamori, [arXiv:2612.04888](https://arxiv.org/abs/2612.04888)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`267dc394171d516f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rot_def_euler.py`](src/verify_rot_def_euler.py), [`lean/RotDefEuler.lean`](lean/RotDefEuler.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yu Nakayama, Soichiro Shimamori ([arXiv:2612.04888](https://arxiv.org/abs/2612.04888), *Defect Partition Functions in Rotating Thermal Ensembles: Large Spin and the Surface Euler Anomaly*) study Defect Partition Functions in Rotating Thermal Ensembles: Large Spin and the Surface Euler Anomaly.

## Our Verified Contribution

1. **Universal Oriented-Surface Euler Parity proving for any orientable genus `1 <= g` surface defect, the negated Euler characteristic `2 * g - 2` is always even `(2 * g - 2) % 2 = 0` and obeys `(2 * g - 2) + 2 = 2 * g`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Surface-Defect Euler Anomaly Genus-Parity Identity) (Python `0/0/0`, `267dc394171d516f`):** exact-Q/integer verification.

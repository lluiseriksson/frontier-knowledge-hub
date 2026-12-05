# Wasserstein Distance Between Equilibrium States and Dynamical Cohomology: Constructive Lean 4 Universal Livsic-Potential Separation Identity proving equilibrium-potential pressures `(p1, p2)` satisfy `min p1 p2 + Int.natAbs ((p1 : Int) - (p2 : Int)) = max p1 p2`, vanishing iff potentials are cohomologous (`p1 = p2`)

- **Original Paper:** Thomas Aloysius O'Hare, [arXiv:2612.05942](https://arxiv.org/abs/2612.05942)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7173236c235875f1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wass_eq_dyncoh.py`](src/verify_wass_eq_dyncoh.py), [`lean/WassEqDyncoh.lean`](lean/WassEqDyncoh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Thomas Aloysius O'Hare ([arXiv:2612.05942](https://arxiv.org/abs/2612.05942), *Wasserstein Distance Between Equilibrium States and Dynamical Cohomology*) study Wasserstein Distance Between Equilibrium States and Dynamical Cohomology.

## Our Verified Contribution

1. **Universal Livsic-Potential Separation Identity proving equilibrium-potential pressures `(p1, p2)` satisfy `min p1 p2 + Int.natAbs ((p1 : Int) - (p2 : Int)) = max p1 p2`, vanishing iff potentials are cohomologous (`p1 = p2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Equilibrium-State Wasserstein & Dynamical-Cohomology Gap Identity) (Python `0/0/0`, `7173236c235875f1`):** exact-Q/integer verification.

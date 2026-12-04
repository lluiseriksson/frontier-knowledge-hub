# Direct fitting of IFU datacubes by orbit-superposition models: application to early-type galaxies: Constructive Lean 4 Universal Schwarzschild orbital-family budget bound proving non-negative box, tube, and chaotic orbit weights summing to total stellar mass (`wBox + wTube + wChaos = mTot`) bound each component (`wBox <= mTot ∧ wTube <= mTot ∧ wChaos <= mTot`)

- **Original Paper:** Ling Zhu, Hanyuan Zhang, Jesús Falcón-Barroso, Yuchen Ding, Ryan Leaman, Tao Qiu, [arXiv:2612.00661](https://arxiv.org/abs/2612.00661)
- **Date (UTC):** 2026-12-04T07:17:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e3dbae1d353cf0e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ifu_orbit_superpos.py`](src/verify_ifu_orbit_superpos.py), [`lean/IfuOrbitSuperpos.lean`](lean/IfuOrbitSuperpos.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ling Zhu, Hanyuan Zhang, Jesús Falcón-Barroso, Yuchen Ding, Ryan Leaman, Tao Qiu ([arXiv:2612.00661](https://arxiv.org/abs/2612.00661), *Direct fitting of IFU datacubes by orbit-superposition models: application to early-type galaxies*) study Direct fitting of IFU datacubes by orbit-superposition models: application to early-type galaxies.

## Our Verified Contribution

1. **Universal Schwarzschild orbital-family budget bound proving non-negative box, tube, and chaotic orbit weights summing to total stellar mass (`wBox + wTube + wChaos = mTot`) bound each component (`wBox <= mTot ∧ wTube <= mTot ∧ wChaos <= mTot`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (IFU Datacube Orbit-Superposition Non-Negative Mass-Weight Conservation) (Python `0/0/0`, `e3dbae1d353cf0e9`):** exact-Q/integer verification.

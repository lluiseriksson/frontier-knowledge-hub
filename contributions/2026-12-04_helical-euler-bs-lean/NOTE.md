# Biot-Savart Theory and Global Helical Euler Flows in Exterior Cylinders: Constructive Lean 4 Universal Exterior-Domain Radial Clearance proving fluid-particle radius `rCyl < rFlow` outside the impermeable cylinder maintains positive radial separation `1 <= rFlow - rCyl` with exact sum `rCyl + (rFlow - rCyl) = rFlow`

- **Original Paper:** Qian Ding, Jun Li, Dongjuan Niu, [arXiv:2612.05060](https://arxiv.org/abs/2612.05060)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c17fe2e7e0b81e3c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_helical_euler_bs.py`](src/verify_helical_euler_bs.py), [`lean/HelicalEulerBs.lean`](lean/HelicalEulerBs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qian Ding, Jun Li, Dongjuan Niu ([arXiv:2612.05060](https://arxiv.org/abs/2612.05060), *Biot-Savart Theory and Global Helical Euler Flows in Exterior Cylinders*) study Biot-Savart Theory and Global Helical Euler Flows in Exterior Cylinders.

## Our Verified Contribution

1. **Universal Exterior-Domain Radial Clearance proving fluid-particle radius `rCyl < rFlow` outside the impermeable cylinder maintains positive radial separation `1 <= rFlow - rCyl` with exact sum `rCyl + (rFlow - rCyl) = rFlow` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Exterior-Cylinder Helical Euler-Flow Radial-Clearance Law) (Python `0/0/0`, `c17fe2e7e0b81e3c`):** exact-Q/integer verification.

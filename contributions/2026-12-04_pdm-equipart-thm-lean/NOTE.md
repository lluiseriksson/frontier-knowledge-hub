# An equipartition theorem for position-dependent mass particles: Constructive Lean 4 Universal Equipartition Energy Split proving positive kinetic (`1 <= eKin`) and potential (`1 <= ePot`) thermal energies strictly lower-bound total Hamiltonian energy `max eKin ePot < eKin + ePot` with exact potential recovery

- **Original Paper:** Ignacio S. Gomez, Matheus G. A. Santos, Ronaldo Thibes, [arXiv:2612.04730](https://arxiv.org/abs/2612.04730)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ea975f5cb9c86ee0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pdm_equipart_thm.py`](src/verify_pdm_equipart_thm.py), [`lean/PdmEquipartThm.lean`](lean/PdmEquipartThm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ignacio S. Gomez, Matheus G. A. Santos, Ronaldo Thibes ([arXiv:2612.04730](https://arxiv.org/abs/2612.04730), *An equipartition theorem for position-dependent mass particles*) study An equipartition theorem for position-dependent mass particles.

## Our Verified Contribution

1. **Universal Equipartition Energy Split proving positive kinetic (`1 <= eKin`) and potential (`1 <= ePot`) thermal energies strictly lower-bound total Hamiltonian energy `max eKin ePot < eKin + ePot` with exact potential recovery (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Position-Dependent-Mass Equipartition Kinetic-Potential Energy Law) (Python `0/0/0`, `ea975f5cb9c86ee0`):** exact-Q/integer verification.

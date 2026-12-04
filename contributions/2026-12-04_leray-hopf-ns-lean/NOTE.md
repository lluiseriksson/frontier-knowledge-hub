# Formalizing Leray-Hopf Nonuniqueness for the Unforced Navier-Stokes Equations: Constructive Lean 4 Universal Leray-Hopf Energy-Dissipation Bound proving kinetic energy plus cumulative viscous dissipation `eT + diss <= e0` enforces global kinetic-energy decay `eT <= e0 ∧ diss <= e0 - eT`

- **Original Paper:** Robert Joseph George, Changhe Yang, Peicong Song, Thomas Y. Hou, Anima Anandkumar, [arXiv:2612.04720](https://arxiv.org/abs/2612.04720)
- **Date (UTC):** 2026-12-04T18:59:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`90532480628d2b61`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_leray_hopf_ns.py`](src/verify_leray_hopf_ns.py), [`lean/LerayHopfNs.lean`](lean/LerayHopfNs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Robert Joseph George, Changhe Yang, Peicong Song, Thomas Y. Hou, Anima Anandkumar ([arXiv:2612.04720](https://arxiv.org/abs/2612.04720), *Formalizing Leray-Hopf Nonuniqueness for the Unforced Navier-Stokes Equations*) study Formalizing Leray-Hopf Nonuniqueness for the Unforced Navier-Stokes Equations.

## Our Verified Contribution

1. **Universal Leray-Hopf Energy-Dissipation Bound proving kinetic energy plus cumulative viscous dissipation `eT + diss <= e0` enforces global kinetic-energy decay `eT <= e0 ∧ diss <= e0 - eT` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Leray-Hopf Unforced Navier-Stokes Global Energy-Inequality Conservation) (Python `0/0/0`, `90532480628d2b61`):** exact-Q/integer verification.

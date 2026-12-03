# Dynamic model-based verification of hardware architecture selection for a distributed industrial process control system in a chemical plant: Constructive Lean 4 Universal redundant-controller fault-tolerance theorem (`Nmin ≤ Ntot`, `F ≤ Ntot - Nmin`)

- **Original Paper:** Ruslan Zakirzyanov, Gennady Degtyarev, [arXiv:2612.03870](https://arxiv.org/abs/2612.03870)
- **Date (UTC):** 2026-12-03T22:41:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fed858266b93f79f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_apcs_chem_red.py`](src/verify_apcs_chem_red.py), [`lean/ApcsChemRed.lean`](lean/ApcsChemRed.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruslan Zakirzyanov, Gennady Degtyarev ([arXiv:2612.03870](https://arxiv.org/abs/2612.03870), *Dynamic model-based verification of hardware architecture selection for a distributed industrial process control system in a chemical plant*) study Dynamic model-based verification of hardware architecture selection for a distributed industrial process control system in a chemical plant.

## Our Verified Contribution

1. **Universal redundant-controller fault-tolerance theorem (`Nmin ≤ Ntot`, `F ≤ Ntot - Nmin`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Distributed Chemical-Plant `APCS` Hardware Verification: Redundant Quorum Survival) (Python `0/0/0`, `fed858266b93f79f`):** exact-Q/integer verification.

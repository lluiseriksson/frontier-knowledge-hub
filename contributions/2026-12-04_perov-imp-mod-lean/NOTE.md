# Recombination or Transport? Understanding Electronic and Ionic Processes in Perovskite Solar Cells by Combining Impedance and Light-Modulation Spectroscopies: Constructive Lean 4 Universal Mixed-Conductor Admittance Split proving total perovskite capacitance/response `tot = elec + ion` with mobile-ion low-frequency contribution `1 <= ion` satisfies `elec < tot` and `tot - elec = ion`.

- **Original Paper:** Agustin O. Alvarez, Athira Shaji, Max Mundt et al., [arXiv:2611.39735](https://arxiv.org/abs/2611.39735)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1ad1e9e140998621`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_perov_imp_mod.py`](src/verify_perov_imp_mod.py), [`lean/PerovImpMod.lean`](lean/PerovImpMod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Agustin O. Alvarez, Athira Shaji, Max Mundt et al. ([arXiv:2611.39735](https://arxiv.org/abs/2611.39735), *Recombination or Transport? Understanding Electronic and Ionic Processes in Perovskite Solar Cells by Combining Impedance and Light-Modulation Spectroscopies*) study Recombination or Transport? Understanding Electronic and Ionic Processes in Perovskite Solar Cells by Combining Impedance and Light-Modulation Spectroscopies.

## Our Verified Contribution

1. **Universal Mixed-Conductor Admittance Split proving total perovskite capacitance/response `tot = elec + ion` with mobile-ion low-frequency contribution `1 <= ion` satisfies `elec < tot` and `tot - elec = ion`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Perovskite Solar-Cell Electronic-vs-Ionic Impedance Response Partition) (Python `0/0/0`, `1ad1e9e140998621`):** exact-Q/integer verification.

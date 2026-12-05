# Thermodynamic work in the quantum regime: Constructive Lean 4 Universal Second-Law Work Partition proving average quantum work `wTot = dF + wDiss` with strictly positive irreversible work `1 <= wDiss` satisfies `dF < wTot` and exact dissipation `wTot - dF = wDiss`.

- **Original Paper:** Tara Kalsi, Akira Sone, Marcus V. S. Bonança et al., [arXiv:2611.41705](https://arxiv.org/abs/2611.41705)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bb498bdb7dd8f410`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_q_thermo_work.py`](src/verify_q_thermo_work.py), [`lean/QThermoWork.lean`](lean/QThermoWork.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tara Kalsi, Akira Sone, Marcus V. S. Bonança et al. ([arXiv:2611.41705](https://arxiv.org/abs/2611.41705), *Thermodynamic work in the quantum regime*) study Thermodynamic work in the quantum regime.

## Our Verified Contribution

1. **Universal Second-Law Work Partition proving average quantum work `wTot = dF + wDiss` with strictly positive irreversible work `1 <= wDiss` satisfies `dF < wTot` and exact dissipation `wTot - dF = wDiss`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum-Regime Thermodynamic Work Free-Energy Plus Dissipation Identity) (Python `0/0/0`, `bb498bdb7dd8f410`):** exact-Q/integer verification.

# Realization of Quantum Switch with Superconducting Qubits: Constructive Lean 4 Universal Split Conservation proving indefinite-causal-order coherent gain `wCoh` and definite-order classical causal budget `1 <= wDef` (`wCoh + wDef = wTot`) satisfies `wCoh < nTot` and `nTot - wCoh = wDef`

- **Original Paper:** Z. H. Yang, Z. T. Wang, Kaixuan Huang et al., [arXiv:2611.40759](https://arxiv.org/abs/2611.40759)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`adb4d046d6bb5fc0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qswitch_scqubit.py`](src/verify_qswitch_scqubit.py), [`lean/QswitchScqubit.lean`](lean/QswitchScqubit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Z. H. Yang, Z. T. Wang, Kaixuan Huang et al. ([arXiv:2611.40759](https://arxiv.org/abs/2611.40759), *Realization of Quantum Switch with Superconducting Qubits*) study Realization of Quantum Switch with Superconducting Qubits.

## Our Verified Contribution

1. **Universal Split Conservation proving indefinite-causal-order coherent gain `wCoh` and definite-order classical causal budget `1 <= wDef` (`wCoh + wDef = wTot`) satisfies `wCoh < nTot` and `nTot - wCoh = wDef` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Superconducting-Qubit Quantum Switch Coherent-vs-Causal Advantage Split) (Python `0/0/0`, `adb4d046d6bb5fc0`):** exact-Q/integer verification.

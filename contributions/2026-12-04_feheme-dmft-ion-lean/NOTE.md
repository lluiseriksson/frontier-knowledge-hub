# Quantum impurity solver for DFT+DMFT: real-frequency spectral function of Fe-heme on a trapped-ion quantum processor: Constructive Lean 4 Universal Impurity-Bath Qubit Conservation proving total trapped-ion qubits `qTot` partitioned into Fe-3d impurity spin-orbitals `qImp` and discrete DMFT bath orbitals `1 <= qBath` (`qImp + qBath = qTot`) satisfies `qImp < qTot` and `qTot - qImp = qBath`.

- **Original Paper:** Juan W. Pedersen, Evgeny Plekhanov, Kazuhiro Seki et al., [arXiv:2611.36816](https://arxiv.org/abs/2611.36816)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`af265411824c0497`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_feheme_dmft_ion.py`](src/verify_feheme_dmft_ion.py), [`lean/FehemeDmftIon.lean`](lean/FehemeDmftIon.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Juan W. Pedersen, Evgeny Plekhanov, Kazuhiro Seki et al. ([arXiv:2611.36816](https://arxiv.org/abs/2611.36816), *Quantum impurity solver for DFT+DMFT: real-frequency spectral function of Fe-heme on a trapped-ion quantum processor*) study Quantum impurity solver for DFT+DMFT: real-frequency spectral function of Fe-heme on a trapped-ion quantum processor.

## Our Verified Contribution

1. **Universal Impurity-Bath Qubit Conservation proving total trapped-ion qubits `qTot` partitioned into Fe-3d impurity spin-orbitals `qImp` and discrete DMFT bath orbitals `1 <= qBath` (`qImp + qBath = qTot`) satisfies `qImp < qTot` and `qTot - qImp = qBath`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Trapped-Ion DFT+DMFT Fe-Heme Quantum-Impurity Qubit-Register Partition) (Python `0/0/0`, `af265411824c0497`):** exact-Q/integer verification.

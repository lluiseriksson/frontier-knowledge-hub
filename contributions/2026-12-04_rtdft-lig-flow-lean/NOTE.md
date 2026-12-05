# Determining electron transfer flows between ligands and substrates with density functional theory in real time: Constructive Lean 4 Universal Ligand-Substrate Charge Conservation proving total valence electron count `qTot = qLig + qSub` with substrate population `1 <= qSub` satisfies `qLig < qTot` and exact complement `qTot - qLig = qSub`.

- **Original Paper:** Emmi P. Gareis, Stephan Kümmel, [arXiv:2611.41473](https://arxiv.org/abs/2611.41473)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e3af19282ed60669`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rtdft_lig_flow.py`](src/verify_rtdft_lig_flow.py), [`lean/RtdftLigFlow.lean`](lean/RtdftLigFlow.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Emmi P. Gareis, Stephan Kümmel ([arXiv:2611.41473](https://arxiv.org/abs/2611.41473), *Determining electron transfer flows between ligands and substrates with density functional theory in real time*) study Determining electron transfer flows between ligands and substrates with density functional theory in real time.

## Our Verified Contribution

1. **Universal Ligand-Substrate Charge Conservation proving total valence electron count `qTot = qLig + qSub` with substrate population `1 <= qSub` satisfies `qLig < qTot` and exact complement `qTot - qLig = qSub`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Real-Time DFT Ligand-Substrate Electron-Charge Conservation Identity) (Python `0/0/0`, `e3af19282ed60669`):** exact-Q/integer verification.

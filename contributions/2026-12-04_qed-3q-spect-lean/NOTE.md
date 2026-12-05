# Three-qubit entanglement in QED scattering with an entangled spectator: Constructive Lean 4 Universal QED Scattering Tangle Split proving total three-qubit helicity tangle `tTot` decomposed into pairwise two-qubit concurrences `tBi` and genuine tripartite tangle `1 <= tTri` (`tBi + tTri = tTot`) satisfies `tBi < tTot` and `tTot - tBi = tTri`.

- **Original Paper:** Debanil Chowdhury, Maaz Khan, Indranil Chakrabarty et al., [arXiv:2611.41483](https://arxiv.org/abs/2611.41483)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c573ea110dd3cd18`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qed_3q_spect.py`](src/verify_qed_3q_spect.py), [`lean/Qed3qSpect.lean`](lean/Qed3qSpect.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Debanil Chowdhury, Maaz Khan, Indranil Chakrabarty et al. ([arXiv:2611.41483](https://arxiv.org/abs/2611.41483), *Three-qubit entanglement in QED scattering with an entangled spectator*) study Three-qubit entanglement in QED scattering with an entangled spectator.

## Our Verified Contribution

1. **Universal QED Scattering Tangle Split proving total three-qubit helicity tangle `tTot` decomposed into pairwise two-qubit concurrences `tBi` and genuine tripartite tangle `1 <= tTri` (`tBi + tTri = tTot`) satisfies `tBi < tTot` and `tTot - tBi = tTri`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Three-Qubit QED Scattering Bipartite-vs-Genuine-Tripartite Entanglement Split) (Python `0/0/0`, `c573ea110dd3cd18`):** exact-Q/integer verification.

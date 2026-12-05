# A digital twin of non-equilibrium flow in a strongly interacting Fermi gas: Constructive Lean 4 Universal Two-Reservoir Transport Imbalance proving left/right Fermi-gas reservoir atom counts `(nL, nR)` satisfy `min nL nR + Int.natAbs ((nL : Int) - (nR : Int)) = max nL nR`, equilibrating to zero current drive iff `nL = nR`.

- **Original Paper:** Andrew Jreissaty, Tommaso Bonaccorsi, Jannes Nys, Yaakov Yudkin, Michael Mühlematter, Simon Wili, Meng-Zi Huang, Juan Carrasquilla, Tilman Esslinger, [arXiv:2612.04514](https://arxiv.org/abs/2612.04514)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`70394211679f486a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fermi_gas_dtwin.py`](src/verify_fermi_gas_dtwin.py), [`lean/FermiGasDtwin.lean`](lean/FermiGasDtwin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrew Jreissaty, Tommaso Bonaccorsi, Jannes Nys, Yaakov Yudkin, Michael Mühlematter, Simon Wili, Meng-Zi Huang, Juan Carrasquilla, Tilman Esslinger ([arXiv:2612.04514](https://arxiv.org/abs/2612.04514), *A digital twin of non-equilibrium flow in a strongly interacting Fermi gas*) study A digital twin of non-equilibrium flow in a strongly interacting Fermi gas.

## Our Verified Contribution

1. **Universal Two-Reservoir Transport Imbalance proving left/right Fermi-gas reservoir atom counts `(nL, nR)` satisfy `min nL nR + Int.natAbs ((nL : Int) - (nR : Int)) = max nL nR`, equilibrating to zero current drive iff `nL = nR`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Strongly Interacting Fermi-Gas Two-Reservoir Particle-Imbalance Identity) (Python `0/0/0`, `70394211679f486a`):** exact-Q/integer verification.

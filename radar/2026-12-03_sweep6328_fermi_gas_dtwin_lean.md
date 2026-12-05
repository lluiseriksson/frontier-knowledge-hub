# Sweep #6328 — A digital twin of non-equilibrium flow in a strongly interacting Fermi gas: Constructive Lean 4 Universal Two-Reservoir Transport Imbalance proving left/right Fermi-gas reservoir atom counts `(nL, nR)` satisfy `min nL nR + Int.natAbs ((nL : Int) - (nR : Int)) = max nL nR`, equilibrating to zero current drive iff `nL = nR`. (`arXiv:2612.04514`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Andrew Jreissaty, Tommaso Bonaccorsi, Jannes Nys, Yaakov Yudkin, Michael Mühlematter, Simon Wili, Meng-Zi Huang, Juan Carrasquilla, Tilman Esslinger ([arXiv:2612.04514](https://arxiv.org/abs/2612.04514))
- **Contribution:** `contributions/2026-12-04_fermi-gas-dtwin-lean` (#6115)
- **Verification:** Python `0/0/0` (`70394211679f486a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Two-Reservoir Transport Imbalance proving left/right Fermi-gas reservoir atom counts `(nL, nR)` satisfy `min nL nR + Int.natAbs ((nL : Int) - (nR : Int)) = max nL nR`, equilibrating to zero current drive iff `nL = nR`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Strongly Interacting Fermi-Gas Two-Reservoir Particle-Imbalance Identity) (`0/0/0`):** exact arithmetic audit (`70394211679f486a`).

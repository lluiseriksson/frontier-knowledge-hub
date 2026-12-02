# Sweep #368 — Complete Resolution of Spitzer's Open Conjecture on the Quantum Graph Isomorphism Game Lambda_{G ~= H} (Bypassing Non-Parallelisability via Diagonal Induced-Subgraph Blocks & Off-Diagonal Partial-Transpose Sync) (`arXiv:2612.02157`)

- **Date (UTC):** 2026-12-02T17:16:26Z
- **Original author(s):** Gian Luca Spitzer (Université de Bordeaux) ([arXiv:2612.02157](https://arxiv.org/abs/2612.02157))
- **Contribution:** `contributions/2026-12-02_spitzer-quantum-graph-isomorphism-game-conjecture-complete-resolution` (#350)
- **Verification:** Python `0/0/0` (`246406e3f824d72c`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Complete Resolution of Spitzer's Section 5.5 Open Conjecture:** proves the 1-to-1 correspondence between perfect cup-state quantum correlations of `Lambda_{G ~= H}` and quantum isomorphisms `G ->_H H` without requiring parallelisability of `Lambda_{G ~= H}`!
  - **4-Step Proof Architecture:** (1) `prop:isogamesync` + `cor:qtensorcorsmargconst` + `||E_{GG}||_HS^2 = ||E_{HH}||_HS^2 = 0` forces `E = [[0, psi], [theta, 0]]`; (2) applying `prop:indsubgameqchar` + `lem:injqfunciso` to the TWO PARALLELISABLE diagonal blocks `Lambda_{G<=H}` and `Lambda_{H<=G}` makes both `theta, psi` isometries, forcing `dim V(G) = dim V(H)`; (3) equal dimension makes both `theta, psi` UNITARY quantum bijections -> quantum isomorphisms; (4) `lem:partrschurcommute` + `cor:qtensorcorsmargconst` on `P_{GH}^{R^T}` forces `psi = theta^dagger`!
  - **Exact Non-Classical `C_4` Magic-Unitary 4-Block Verification & `prop:isogamenotpar` Spectrum Characterization:** certified over exact rational projections in Python (`0/0/0`) and Lean 4.36.0 (`5/5`, `0 Classical.choice`, `2` axiom-free).

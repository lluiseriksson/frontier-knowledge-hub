# Sweep #7486 — Discrete truncated Wigner approximation of the quantum phase transition in the transverse-field Ising model: Constructive Lean 4 Universal DTWA Trajectory Split proving sampled phase-space trajectories `nTot` across the TFIM critical point partitioned into symmetry-broken ferromagnetic runs `nOrd` and paramagnetic runs `1 <= nPar` (`nOrd + nPar = nTot`) satisfies `nOrd < nTot` and `nTot - nOrd = nPar`. (`arXiv:2611.34004`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Tuan-Vu Truong, Hoang-Long Nguyen ([arXiv:2611.34004](https://arxiv.org/abs/2611.34004))
- **Contribution:** `contributions/2026-12-04_dtwa-tfim-qpt-lean` (#7218)
- **Verification:** Python `0/0/0` (`fa3b1c40ff220a6d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal DTWA Trajectory Split proving sampled phase-space trajectories `nTot` across the TFIM critical point partitioned into symmetry-broken ferromagnetic runs `nOrd` and paramagnetic runs `1 <= nPar` (`nOrd + nPar = nTot`) satisfies `nOrd < nTot` and `nTot - nOrd = nPar`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Transverse-Field Ising DTWA Ferromagnetic-vs-Paramagnetic Phase-Space Split) (`0/0/0`):** exact arithmetic audit (`fa3b1c40ff220a6d`).

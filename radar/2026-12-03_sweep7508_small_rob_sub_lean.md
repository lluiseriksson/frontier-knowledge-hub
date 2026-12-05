# Sweep #7508 — Systematic study of the performance of small robots on controlled laboratory substrates: Constructive Lean 4 Universal Substrate-Slip Conservation proving nominal rigid-ground stride speed `vNom` partitioned into actual granular-substrate forward speed `vEff` and yielding-substrate slip loss `1 <= vSlp` (`vEff + vSlp = vNom`) satisfies `vEff < vNom` and `vNom - vEff = vSlp`. (`arXiv:2611.33702`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Chen Li, Aaron M. Hoover, Paul Birkmeyer et al. ([arXiv:2611.33702](https://arxiv.org/abs/2611.33702))
- **Contribution:** `contributions/2026-12-04_small-rob-sub-lean` (#7240)
- **Verification:** Python `0/0/0` (`9ce68e6fa20b8b8b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Substrate-Slip Conservation proving nominal rigid-ground stride speed `vNom` partitioned into actual granular-substrate forward speed `vEff` and yielding-substrate slip loss `1 <= vSlp` (`vEff + vSlp = vNom`) satisfies `vEff < vNom` and `vNom - vEff = vSlp`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Granular-Substrate Small-Robot Forward-Speed vs Slip-Loss Kinematic Partition) (`0/0/0`):** exact arithmetic audit (`9ce68e6fa20b8b8b`).

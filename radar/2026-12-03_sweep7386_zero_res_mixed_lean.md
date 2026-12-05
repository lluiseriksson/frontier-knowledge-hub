# Sweep #7386 — Review on zero-resistance phenomena in mixed phases: Constructive Lean 4 Universal Mixed-Phase Volume Conservation proving total sample volume `vTot` partitioned into percolating zero-resistance superconducting fraction `vSc` and coexisting normal-metal/insulating phase `1 <= vNor` (`vSc + vNor = vTot`) satisfies `vSc < vTot` and `vTot - vSc = vNor`. (`arXiv:2611.36438`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Ji-Hai Yuan, Ya-Dong Gu, Qing-Song Liu et al. ([arXiv:2611.36438](https://arxiv.org/abs/2611.36438))
- **Contribution:** `contributions/2026-12-04_zero-res-mixed-lean` (#7124)
- **Verification:** Python `0/0/0` (`37f4b80938aac02f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Mixed-Phase Volume Conservation proving total sample volume `vTot` partitioned into percolating zero-resistance superconducting fraction `vSc` and coexisting normal-metal/insulating phase `1 <= vNor` (`vSc + vNor = vTot`) satisfies `vSc < vTot` and `vTot - vSc = vNor`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Mixed-Phase Zero-Resistance Percolating Superconducting-vs-Normal Volume Split) (`0/0/0`):** exact arithmetic audit (`37f4b80938aac02f`).

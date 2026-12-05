# Sweep #7477 — Nontrivial criticality and weakly first-order transitions in the frustrated spin-1 chain with single-ion anisotropy: Constructive Lean 4 Universal Spin-1 Local-Weight Conservation proving total spin-1 local probability `wTot` split between single-ion-favored `Sz=0` weight `w0` and magnetic `Sz=+-1` weight `1 <= wPm` (`w0 + wPm = wTot`) satisfies `w0 < wTot` and `wTot - w0 = wPm`. (`arXiv:2611.34145`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Qiang Luo, Shijie Hu, Jize Zhao et al. ([arXiv:2611.34145](https://arxiv.org/abs/2611.34145))
- **Contribution:** `contributions/2026-12-04_frust-s1-aniso-lean` (#7209)
- **Verification:** Python `0/0/0` (`1cc7c0e9e4b33ef2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Spin-1 Local-Weight Conservation proving total spin-1 local probability `wTot` split between single-ion-favored `Sz=0` weight `w0` and magnetic `Sz=+-1` weight `1 <= wPm` (`w0 + wPm = wTot`) satisfies `w0 < wTot` and `wTot - w0 = wPm`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Frustrated Spin-1 Chain Large-D Anisotropy Sz=0 vs Sz=+-1 State-Weight Split) (`0/0/0`):** exact arithmetic audit (`1cc7c0e9e4b33ef2`).

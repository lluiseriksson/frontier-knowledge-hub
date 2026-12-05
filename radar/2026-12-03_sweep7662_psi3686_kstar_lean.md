# Sweep #7662 — Theoretical study of the $ψ(3686)\to\bar{p}K^*(892)Σ^+$ and the $ψ(3686)\to\bar{p}K^+Σ^*(1385)$ reactions: Constructive Lean 4 Universal Isobar Partial-Width Split proving total charmonium three-body decay rate `wTot` decomposed into dominant intermediate `K*(892)`/`Sigma*` resonance pole `wRes` and background subthreshold rescattering `1 <= wBkg` (`wRes + wBkg = wTot`) satisfies `wRes < wTot` and `wTot - wRes = wBkg`. (`arXiv:2611.41447`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Wen-Tao Lyu, Fernando César Sobrinho, Man-Yu Duan et al. ([arXiv:2611.41447](https://arxiv.org/abs/2611.41447))
- **Contribution:** `contributions/2026-12-04_psi3686-kstar-lean` (#7394)
- **Verification:** Python `0/0/0` (`e3d75bbc4cbe56e8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Isobar Partial-Width Split proving total charmonium three-body decay rate `wTot` decomposed into dominant intermediate `K*(892)`/`Sigma*` resonance pole `wRes` and background subthreshold rescattering `1 <= wBkg` (`wRes + wBkg = wTot`) satisfies `wRes < wTot` and `wTot - wRes = wBkg`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Charmonium Psi(3686) Three-Body Decay K*(892) vs Sigma*(1385) Partial-Width Partition) (`0/0/0`):** exact arithmetic audit (`e3d75bbc4cbe56e8`).

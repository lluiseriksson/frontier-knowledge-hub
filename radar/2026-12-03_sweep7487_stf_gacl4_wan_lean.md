# Sweep #7487 — Wannier-Based Low-Energy Electronic Structure Analysis of $λ$-(STF)$_2$GaCl$_4$: Constructive Lean 4 Universal Wannier Downfolding proving total DFT Kohn-Sham bands `nTot` partitioned into active frontier molecular Wannier orbitals `1 <= nWan` and integrated-out remote bands `nRem` (`nWan + nRem = nTot`) satisfies `nRem < nTot` and `nTot - nWan = nRem`. (`arXiv:2611.34000`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Arifa D. Agustin, Aulia A. Firdaus, Fathan M. Santana et al. ([arXiv:2611.34000](https://arxiv.org/abs/2611.34000))
- **Contribution:** `contributions/2026-12-04_stf-gacl4-wan-lean` (#7219)
- **Verification:** Python `0/0/0` (`2bd8b6e76cc4a731`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Wannier Downfolding proving total DFT Kohn-Sham bands `nTot` partitioned into active frontier molecular Wannier orbitals `1 <= nWan` and integrated-out remote bands `nRem` (`nWan + nRem = nTot`) satisfies `nRem < nTot` and `nTot - nWan = nRem`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Organic Conductor lambda-(STF)2GaCl4 Active-Wannier vs High-Energy Band Downfolding) (`0/0/0`):** exact arithmetic audit (`2bd8b6e76cc4a731`).

# Sweep #7243 — Discovery of Trailing Spiral Dust Alignment in the Dust Polarization of HL Tau at $λ= 2.1$ mm: Constructive Lean 4 Universal Polarization-Mode Split proving total 2.1 mm polarized intensity `pTot` partitioned into axisymmetric azimuthal component `pAzi` and trailing-spiral alignment component `1 <= pSpi` (`pAzi + pSpi = pTot`) satisfies `pAzi < pTot` and `pTot - pAzi = pSpi`. (`arXiv:2611.34613`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Yi-Wei Jerry Xu, Leslie W. Looney, Ian W. Stephens et al. ([arXiv:2611.34613](https://arxiv.org/abs/2611.34613))
- **Contribution:** `contributions/2026-12-04_hltau-21mm-pol-lean` (#6981)
- **Verification:** Python `0/0/0` (`f505eeae958726cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Polarization-Mode Split proving total 2.1 mm polarized intensity `pTot` partitioned into axisymmetric azimuthal component `pAzi` and trailing-spiral alignment component `1 <= pSpi` (`pAzi + pSpi = pTot`) satisfies `pAzi < pTot` and `pTot - pAzi = pSpi`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (HL Tau 2.1 mm Dust-Polarization Azimuthal-vs-Trailing-Spiral Mode Partition) (`0/0/0`):** exact arithmetic audit (`f505eeae958726cd`).

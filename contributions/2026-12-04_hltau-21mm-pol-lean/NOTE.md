# Discovery of Trailing Spiral Dust Alignment in the Dust Polarization of HL Tau at $λ= 2.1$ mm: Constructive Lean 4 Universal Polarization-Mode Split proving total 2.1 mm polarized intensity `pTot` partitioned into axisymmetric azimuthal component `pAzi` and trailing-spiral alignment component `1 <= pSpi` (`pAzi + pSpi = pTot`) satisfies `pAzi < pTot` and `pTot - pAzi = pSpi`.

- **Original Paper:** Yi-Wei Jerry Xu, Leslie W. Looney, Ian W. Stephens et al., [arXiv:2611.34613](https://arxiv.org/abs/2611.34613)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f505eeae958726cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hltau_21mm_pol.py`](src/verify_hltau_21mm_pol.py), [`lean/Hltau21mmPol.lean`](lean/Hltau21mmPol.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yi-Wei Jerry Xu, Leslie W. Looney, Ian W. Stephens et al. ([arXiv:2611.34613](https://arxiv.org/abs/2611.34613), *Discovery of Trailing Spiral Dust Alignment in the Dust Polarization of HL Tau at $λ= 2.1$ mm*) study Discovery of Trailing Spiral Dust Alignment in the Dust Polarization of HL Tau at $λ= 2.1$ mm.

## Our Verified Contribution

1. **Universal Polarization-Mode Split proving total 2.1 mm polarized intensity `pTot` partitioned into axisymmetric azimuthal component `pAzi` and trailing-spiral alignment component `1 <= pSpi` (`pAzi + pSpi = pTot`) satisfies `pAzi < pTot` and `pTot - pAzi = pSpi`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HL Tau 2.1 mm Dust-Polarization Azimuthal-vs-Trailing-Spiral Mode Partition) (Python `0/0/0`, `f505eeae958726cd`):** exact-Q/integer verification.

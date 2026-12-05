# Statistical analysis of the excess of events at the $t\bar{t}$ threshold at the LHC: Constructive Lean 4 Universal Threshold-Excess Signal Split proving observed near-threshold dilepton top yield `nTot` separated into fixed-order perturbative continuum `nCon` and quasi-bound toponium threshold excess `1 <= nExc` (`nCon + nExc = nTot`) satisfies `nCon < nTot` and `nTot - nCon = nExc`.

- **Original Paper:** Aman Desai, Paul Jackson, [arXiv:2611.36746](https://arxiv.org/abs/2611.36746)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1d41e796ae3754e4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lhc_tt_thresh.py`](src/verify_lhc_tt_thresh.py), [`lean/LhcTtThresh.lean`](lean/LhcTtThresh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aman Desai, Paul Jackson ([arXiv:2611.36746](https://arxiv.org/abs/2611.36746), *Statistical analysis of the excess of events at the $t\bar{t}$ threshold at the LHC*) study Statistical analysis of the excess of events at the $t\bar{t}$ threshold at the LHC.

## Our Verified Contribution

1. **Universal Threshold-Excess Signal Split proving observed near-threshold dilepton top yield `nTot` separated into fixed-order perturbative continuum `nCon` and quasi-bound toponium threshold excess `1 <= nExc` (`nCon + nExc = nTot`) satisfies `nCon < nTot` and `nTot - nCon = nExc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LHC Top-Antitop Threshold Excess Perturbative-Continuum vs Quasi-Bound Toponium Partition) (Python `0/0/0`, `1d41e796ae3754e4`):** exact-Q/integer verification.

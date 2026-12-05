# Higher logarithmic accuracy with disordered parton showers: Constructive Lean 4 Universal Shower-Accuracy Split proving non-global observable weight `wTot` decomposed into baseline NLL dipole emission `wNll` and subleading disordered soft-gluon matching `1 <= wSub` (`wNll + wSub = wTot`) satisfies `wNll < wTot` and `wTot - wNll = wSub`.

- **Original Paper:** Melissa van Beekveld, Silvia Ferrario Ravasio, Keith Hamilton et al., [arXiv:2611.38143](https://arxiv.org/abs/2611.38143)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`88b44f5be756076e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_disord_ps_log.py`](src/verify_disord_ps_log.py), [`lean/DisordPsLog.lean`](lean/DisordPsLog.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Melissa van Beekveld, Silvia Ferrario Ravasio, Keith Hamilton et al. ([arXiv:2611.38143](https://arxiv.org/abs/2611.38143), *Higher logarithmic accuracy with disordered parton showers*) study Higher logarithmic accuracy with disordered parton showers.

## Our Verified Contribution

1. **Universal Shower-Accuracy Split proving non-global observable weight `wTot` decomposed into baseline NLL dipole emission `wNll` and subleading disordered soft-gluon matching `1 <= wSub` (`wNll + wSub = wTot`) satisfies `wNll < wTot` and `wTot - wNll = wSub`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Disordered Parton-Shower NLL-Plus-Subleading-Logarithm Evolution Split) (Python `0/0/0`, `88b44f5be756076e`):** exact-Q/integer verification.

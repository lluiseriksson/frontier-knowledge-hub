# Nonlinear Antimagnonics: Constructive Lean 4 Universal Magnon-Antimagnon Budget proving total nonlinear spin-wave excitation density `nTot` partitioned into positive-energy magnons `nMag` and negative-energy antimagnons `1 <= nAnti` (`nMag + nAnti = nTot`) satisfies `nMag < nTot` and `nTot - nMag = nAnti`.

- **Original Paper:** A. L. Bassant, R. A. Duine, G. E. W. Bauer et al., [arXiv:2611.37047](https://arxiv.org/abs/2611.37047)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6c48bd8f1ffe0cc5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nl_antimagnon.py`](src/verify_nl_antimagnon.py), [`lean/NlAntimagnon.lean`](lean/NlAntimagnon.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. L. Bassant, R. A. Duine, G. E. W. Bauer et al. ([arXiv:2611.37047](https://arxiv.org/abs/2611.37047), *Nonlinear Antimagnonics*) study Nonlinear Antimagnonics.

## Our Verified Contribution

1. **Universal Magnon-Antimagnon Budget proving total nonlinear spin-wave excitation density `nTot` partitioned into positive-energy magnons `nMag` and negative-energy antimagnons `1 <= nAnti` (`nMag + nAnti = nTot`) satisfies `nMag < nTot` and `nTot - nMag = nAnti`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Nonlinear Antimagnonics Magnon-vs-Antimagnon Excitation-Mode Partition) (Python `0/0/0`, `6c48bd8f1ffe0cc5`):** exact-Q/integer verification.

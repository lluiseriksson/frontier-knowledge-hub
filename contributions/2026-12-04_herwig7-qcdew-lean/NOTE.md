# Testing and Tuning the Interleaved QCD+QED+EW Angular-Ordered Shower in Herwig 7: Constructive Lean 4 Universal Interleaved-Branching Split proving total collinear parton-shower splitting multiplicity `nTot` partitioned into strong gluon-quark emissions `nQcd` and interleaved photon/W/Z/H emissions `1 <= nEw` (`nQcd + nEw = nTot`) satisfies `nQcd < nTot` and `nTot - nQcd = nEw`.

- **Original Paper:** M. R. Masouminia, M. H. Seymour, S. Sule, [arXiv:2611.36403](https://arxiv.org/abs/2611.36403)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b20b8e92f6408624`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_herwig7_qcdew.py`](src/verify_herwig7_qcdew.py), [`lean/Herwig7Qcdew.lean`](lean/Herwig7Qcdew.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

M. R. Masouminia, M. H. Seymour, S. Sule ([arXiv:2611.36403](https://arxiv.org/abs/2611.36403), *Testing and Tuning the Interleaved QCD+QED+EW Angular-Ordered Shower in Herwig 7*) study Testing and Tuning the Interleaved QCD+QED+EW Angular-Ordered Shower in Herwig 7.

## Our Verified Contribution

1. **Universal Interleaved-Branching Split proving total collinear parton-shower splitting multiplicity `nTot` partitioned into strong gluon-quark emissions `nQcd` and interleaved photon/W/Z/H emissions `1 <= nEw` (`nQcd + nEw = nTot`) satisfies `nQcd < nTot` and `nTot - nQcd = nEw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Herwig 7 Interleaved Angular-Ordered Shower Strong-QCD vs QED/EW Emission Budget) (Python `0/0/0`, `b20b8e92f6408624`):** exact-Q/integer verification.

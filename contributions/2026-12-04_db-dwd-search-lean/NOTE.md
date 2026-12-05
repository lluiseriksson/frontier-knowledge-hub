# The Search for DB Double White Dwarf Binary Candidates from DESI, SDSS, and LAMOST: Constructive Lean 4 Universal DB-WD Binary Partition proving partitioning `tot` spectroscopic DB white dwarfs into RV-variable binary candidates `1 <= nBin` and non-variable singles `nSin` (`nBin + nSin = tot`) satisfies `nSin < tot` and `tot - nBin = nSin`.

- **Original Paper:** Keyan Li, Huahui Yan, Jingkun Zhao et al., [arXiv:2611.35579](https://arxiv.org/abs/2611.35579)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ddaf3da75dafa40e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_db_dwd_search.py`](src/verify_db_dwd_search.py), [`lean/DbDwdSearch.lean`](lean/DbDwdSearch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Keyan Li, Huahui Yan, Jingkun Zhao et al. ([arXiv:2611.35579](https://arxiv.org/abs/2611.35579), *The Search for DB Double White Dwarf Binary Candidates from DESI, SDSS, and LAMOST*) study The Search for DB Double White Dwarf Binary Candidates from DESI, SDSS, and LAMOST.

## Our Verified Contribution

1. **Universal DB-WD Binary Partition proving partitioning `tot` spectroscopic DB white dwarfs into RV-variable binary candidates `1 <= nBin` and non-variable singles `nSin` (`nBin + nSin = tot`) satisfies `nSin < tot` and `tot - nBin = nSin`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DESI/SDSS/LAMOST DB Double-White-Dwarf Binary Candidate Census Conservation) (Python `0/0/0`, `ddaf3da75dafa40e`):** exact-Q/integer verification.

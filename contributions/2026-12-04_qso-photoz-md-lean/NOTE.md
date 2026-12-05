# Native Missing-Data Handling for Quasar Photometric Redshifts in Multiwavelength Surveys: Constructive Lean 4 Universal Filter-Coverage Partition proving partitioning `tot` multiwavelength photometric bands into detected bands `obs` and natively masked missing bands `1 <= miss` (`obs + miss = tot`) satisfies `obs < tot` and `tot - obs = miss`.

- **Original Paper:** Mostafa Ahmed, John Y. H. Soo, [arXiv:2611.40725](https://arxiv.org/abs/2611.40725)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ac75cfd5d0536fd1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qso_photoz_md.py`](src/verify_qso_photoz_md.py), [`lean/QsoPhotozMd.lean`](lean/QsoPhotozMd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mostafa Ahmed, John Y. H. Soo ([arXiv:2611.40725](https://arxiv.org/abs/2611.40725), *Native Missing-Data Handling for Quasar Photometric Redshifts in Multiwavelength Surveys*) study Native Missing-Data Handling for Quasar Photometric Redshifts in Multiwavelength Surveys.

## Our Verified Contribution

1. **Universal Filter-Coverage Partition proving partitioning `tot` multiwavelength photometric bands into detected bands `obs` and natively masked missing bands `1 <= miss` (`obs + miss = tot`) satisfies `obs < tot` and `tot - obs = miss`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multiwavelength Quasar Photo-z Observed-vs-Missing Filter-Band Conservation) (Python `0/0/0`, `ac75cfd5d0536fd1`):** exact-Q/integer verification.

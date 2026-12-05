# Sweep #7047 — Native Missing-Data Handling for Quasar Photometric Redshifts in Multiwavelength Surveys: Constructive Lean 4 Universal Filter-Coverage Partition proving partitioning `tot` multiwavelength photometric bands into detected bands `obs` and natively masked missing bands `1 <= miss` (`obs + miss = tot`) satisfies `obs < tot` and `tot - obs = miss`. (`arXiv:2611.40725`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Mostafa Ahmed, John Y. H. Soo ([arXiv:2611.40725](https://arxiv.org/abs/2611.40725))
- **Contribution:** `contributions/2026-12-04_qso-photoz-md-lean` (#6785)
- **Verification:** Python `0/0/0` (`ac75cfd5d0536fd1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Filter-Coverage Partition proving partitioning `tot` multiwavelength photometric bands into detected bands `obs` and natively masked missing bands `1 <= miss` (`obs + miss = tot`) satisfies `obs < tot` and `tot - obs = miss`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Multiwavelength Quasar Photo-z Observed-vs-Missing Filter-Band Conservation) (`0/0/0`):** exact arithmetic audit (`ac75cfd5d0536fd1`).

# Sweep #6629 — Mixed-Frequency Considerations for Functional VARs: Constructive Lean 4 Universal Mixed-Frequency Observation Gain proving observing `2 <= mSub` high-frequency sub-periods (e.g., `3` months per quarter) over `1 <= tLow` low-frequency periods strictly increases sample count `tLow < mSub * tLow` by exact intra-period observations `(mSub - 1) * tLow`. (`arXiv:2612.05536`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Stephanie Ettmeier, Chi Hyun Kim, Frank Schorfheide ([arXiv:2612.05536](https://arxiv.org/abs/2612.05536))
- **Contribution:** `contributions/2026-12-04_mf-func-var-lean` (#6368)
- **Verification:** Python `0/0/0` (`29349d66871bc4d8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Mixed-Frequency Observation Gain proving observing `2 <= mSub` high-frequency sub-periods (e.g., `3` months per quarter) over `1 <= tLow` low-frequency periods strictly increases sample count `tLow < mSub * tLow` by exact intra-period observations `(mSub - 1) * tLow`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Mixed-Frequency Functional VAR High-to-Low Temporal Disaggregation Gain) (`0/0/0`):** exact arithmetic audit (`29349d66871bc4d8`).

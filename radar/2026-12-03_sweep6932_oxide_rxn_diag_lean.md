# Sweep #6932 — Automated mapping of reaction phase diagrams in complex oxides: Constructive Lean 4 Universal Oxide-Hull Phase Partition proving partitioning `tot` candidate oxide phases into on-hull stable phases `stab` and above-hull metastable phases `1 <= mPh` (`stab + mPh = tot`) satisfies `stab < tot` and `tot - stab = mPh`. (`arXiv:2611.39849`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Jianghao Jin, Jinlin Feng, Yidong Huang et al. ([arXiv:2611.39849](https://arxiv.org/abs/2611.39849))
- **Contribution:** `contributions/2026-12-04_oxide-rxn-diag-lean` (#6671)
- **Verification:** Python `0/0/0` (`4ec0cac6fcbfe39a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Oxide-Hull Phase Partition proving partitioning `tot` candidate oxide phases into on-hull stable phases `stab` and above-hull metastable phases `1 <= mPh` (`stab + mPh = tot`) satisfies `stab < tot` and `tot - stab = mPh`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Complex-Oxide Reaction Phase-Diagram Convex-Hull Stability Partition) (`0/0/0`):** exact arithmetic audit (`4ec0cac6fcbfe39a`).

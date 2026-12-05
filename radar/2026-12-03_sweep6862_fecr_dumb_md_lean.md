# Sweep #6862 — Path-Resolved Molecular Dynamics Framework for Dumbbell-Interstitial Transport in Fe-Cr Alloys: Constructive Lean 4 Universal Dumbbell-Migration Pathway Partition proving partitioning `tot` interstitial dumbbell hops into Fe-Fe `hFF`, mixed Fe-Cr `hFC`, and Cr-Cr `1 <= hCC` (`hFF + hFC + hCC = tot`) satisfies `hFF + hFC < tot` and `tot - (hFF + hFC) = hCC`. (`arXiv:2611.41532`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Yasir Mahmood, Mathew M. Swisher, Sourabh Bhagwan Kadambi et al. ([arXiv:2611.41532](https://arxiv.org/abs/2611.41532))
- **Contribution:** `contributions/2026-12-04_fecr-dumb-md-lean` (#6601)
- **Verification:** Python `0/0/0` (`ae675bcef251f358`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Dumbbell-Migration Pathway Partition proving partitioning `tot` interstitial dumbbell hops into Fe-Fe `hFF`, mixed Fe-Cr `hFC`, and Cr-Cr `1 <= hCC` (`hFF + hFC + hCC = tot`) satisfies `hFF + hFC < tot` and `tot - (hFF + hFC) = hCC`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Fe-Cr Alloy Dumbbell-Interstitial Three-Species Hop-Pathway Conservation) (`0/0/0`):** exact arithmetic audit (`ae675bcef251f358`).

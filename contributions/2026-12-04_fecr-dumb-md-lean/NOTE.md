# Path-Resolved Molecular Dynamics Framework for Dumbbell-Interstitial Transport in Fe-Cr Alloys: Constructive Lean 4 Universal Dumbbell-Migration Pathway Partition proving partitioning `tot` interstitial dumbbell hops into Fe-Fe `hFF`, mixed Fe-Cr `hFC`, and Cr-Cr `1 <= hCC` (`hFF + hFC + hCC = tot`) satisfies `hFF + hFC < tot` and `tot - (hFF + hFC) = hCC`.

- **Original Paper:** Yasir Mahmood, Mathew M. Swisher, Sourabh Bhagwan Kadambi et al., [arXiv:2611.41532](https://arxiv.org/abs/2611.41532)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ae675bcef251f358`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fecr_dumb_md.py`](src/verify_fecr_dumb_md.py), [`lean/FecrDumbMd.lean`](lean/FecrDumbMd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yasir Mahmood, Mathew M. Swisher, Sourabh Bhagwan Kadambi et al. ([arXiv:2611.41532](https://arxiv.org/abs/2611.41532), *Path-Resolved Molecular Dynamics Framework for Dumbbell-Interstitial Transport in Fe-Cr Alloys*) study Path-Resolved Molecular Dynamics Framework for Dumbbell-Interstitial Transport in Fe-Cr Alloys.

## Our Verified Contribution

1. **Universal Dumbbell-Migration Pathway Partition proving partitioning `tot` interstitial dumbbell hops into Fe-Fe `hFF`, mixed Fe-Cr `hFC`, and Cr-Cr `1 <= hCC` (`hFF + hFC + hCC = tot`) satisfies `hFF + hFC < tot` and `tot - (hFF + hFC) = hCC`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fe-Cr Alloy Dumbbell-Interstitial Three-Species Hop-Pathway Conservation) (Python `0/0/0`, `ae675bcef251f358`):** exact-Q/integer verification.

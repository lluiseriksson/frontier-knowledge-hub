# When Is Posted Pricing Optimal for Selling Information: Constructive Lean 4 Universal Monopoly Revenue Max 1/4 & Welfare Accounting Identity, Universal Blackwell Value-of-Information Bound & Zero-Axiom [] Split Kernel

- **Original Paper:** Keita Kuwahara, Konan Shimizu, Ayano Yago, [arXiv:2612.03040](https://arxiv.org/abs/2612.03040)
- **Date (UTC):** 2026-12-03T12:59:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ddf46ae51c6a001b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_posted_pricing_selling_information.py`](src/verify_posted_pricing_selling_information.py), [`lean/PostedPricingSellingInformation.lean`](lean/PostedPricingSellingInformation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Keita Kuwahara, Konan Shimizu, and Ayano Yago ([arXiv:2612.03040](https://arxiv.org/abs/2612.03040), *When Is Posted Pricing Optimal for Selling Information?*) derive integral-inequality conditions characterizing when single posted-price full-information sales maximize monopolistic revenue.

## Our Verified Contribution

1. **Universal Monopoly Posted-Price Revenue Optimality `p(D - p) <= D^2 / 4` & Exact Welfare Accounting Identity `2*Rev + 2*CS + 2*DWL = D^2`, Universal Binary Blackwell Value-of-Information Formula `D - max(mu, D - mu) = min(mu, D - mu) <= D/2` & Zero-Axiom `[]` Welfare Split Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively optimal posted pricing and Blackwell information-value bounds.
2. **Posted-Price Revenue Grid, Welfare Split `(Rev=1/4, CS=1/8, DWL=1/8)` & 11-Prior Blackwell Value Audit (Python `0/0/0`):** certifies exact rational information-pricing identities.

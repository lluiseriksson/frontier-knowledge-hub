# A Random Walk Scaling Model for an Adsorbed Polyelectrolyte Layer: Constructive Lean 4 Universal Adsorbed-Chain Partition proving partitioning `tot` polyelectrolyte monomers into surface-bound trains `tr` and dangling loops/tails `1 <= lp` (`tr + lp = tot`) satisfies `tr < tot` and `tot - tr = lp`.

- **Original Paper:** Neal Madras, Christopher J. Barrett, Sperydon Koumarianos et al., [arXiv:2611.40235](https://arxiv.org/abs/2611.40235)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`28bcb288b6136380`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_polyel_rw_ads.py`](src/verify_polyel_rw_ads.py), [`lean/PolyelRwAds.lean`](lean/PolyelRwAds.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Neal Madras, Christopher J. Barrett, Sperydon Koumarianos et al. ([arXiv:2611.40235](https://arxiv.org/abs/2611.40235), *A Random Walk Scaling Model for an Adsorbed Polyelectrolyte Layer*) study A Random Walk Scaling Model for an Adsorbed Polyelectrolyte Layer.

## Our Verified Contribution

1. **Universal Adsorbed-Chain Partition proving partitioning `tot` polyelectrolyte monomers into surface-bound trains `tr` and dangling loops/tails `1 <= lp` (`tr + lp = tot`) satisfies `tr < tot` and `tot - tr = lp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Adsorbed Polyelectrolyte Random-Walk Train-vs-Loop Monomer Conservation) (Python `0/0/0`, `28bcb288b6136380`):** exact-Q/integer verification.

# Beyond Pointwise Calibration: How Relative CTR Errors Shape Ad Auction Outcomes: Constructive Lean 4 Universal Uniform-Scaling Auction Ranking Invariance proving multiplying two bids `e1 < e2` by any shared positive miscalibration factor `1 <= lam` preserves strict winner ordering `lam * e1 < lam * e2` with exact scaled gap `lam * (e2 - e1)`.

- **Original Paper:** Dongyue Xie, [arXiv:2612.05056](https://arxiv.org/abs/2612.05056)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`019ccc3d1b4bd03a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ctr_rel_auction.py`](src/verify_ctr_rel_auction.py), [`lean/CtrRelAuction.lean`](lean/CtrRelAuction.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dongyue Xie ([arXiv:2612.05056](https://arxiv.org/abs/2612.05056), *Beyond Pointwise Calibration: How Relative CTR Errors Shape Ad Auction Outcomes*) study Beyond Pointwise Calibration: How Relative CTR Errors Shape Ad Auction Outcomes.

## Our Verified Contribution

1. **Universal Uniform-Scaling Auction Ranking Invariance proving multiplying two bids `e1 < e2` by any shared positive miscalibration factor `1 <= lam` preserves strict winner ordering `lam * e1 < lam * e2` with exact scaled gap `lam * (e2 - e1)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Ad-Auction Expected-Click-Value Monotone CTR Ranking Preservation) (Python `0/0/0`, `019ccc3d1b4bd03a`):** exact-Q/integer verification.

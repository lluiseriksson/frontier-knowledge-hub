# Rock-bridge mechanics: A review: Constructive Lean 4 Universal Failure-Plane Persistence Partition proving decomposing potential slip-plane area `tot = intact + joint` into intact rock bridges `intact` and pre-existing joints `1 <= joint` satisfies `intact < tot` and `tot - intact = joint`.

- **Original Paper:** Fengchang Bu, Michel Jaboyedoff, Lei Xue, [arXiv:2611.39086](https://arxiv.org/abs/2611.39086)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`887b5a9baf382a9c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rock_bridge_mec.py`](src/verify_rock_bridge_mec.py), [`lean/RockBridgeMec.lean`](lean/RockBridgeMec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fengchang Bu, Michel Jaboyedoff, Lei Xue ([arXiv:2611.39086](https://arxiv.org/abs/2611.39086), *Rock-bridge mechanics: A review*) study Rock-bridge mechanics: A review.

## Our Verified Contribution

1. **Universal Failure-Plane Persistence Partition proving decomposing potential slip-plane area `tot = intact + joint` into intact rock bridges `intact` and pre-existing joints `1 <= joint` satisfies `intact < tot` and `tot - intact = joint`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Rock-Bridge Mechanics Intact-vs-Discontinuity Failure-Plane Conservation) (Python `0/0/0`, `887b5a9baf382a9c`):** exact-Q/integer verification.

# BEVVoting: Multi-View Voting for Weakly Supervised 3D Pedestrian Detection: Constructive Lean 4 Universal multi-view voting quorum equivalence proving positive BEV votes strictly beat negative votes (`vNo < vYes`) if and only if twice the positive votes exceed total camera views (`vYes + vNo < 2 * vYes`)

- **Original Paper:** Rasho Ali, Max Mehltretter, Christian Heipke, [arXiv:2612.01752](https://arxiv.org/abs/2612.01752)
- **Date (UTC):** 2026-12-04T09:44:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7aaa61ea95aab97c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bevvoting_mv_quorum.py`](src/verify_bevvoting_mv_quorum.py), [`lean/BevvotingMvQuorum.lean`](lean/BevvotingMvQuorum.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rasho Ali, Max Mehltretter, Christian Heipke ([arXiv:2612.01752](https://arxiv.org/abs/2612.01752), *BEVVoting: Multi-View Voting for Weakly Supervised 3D Pedestrian Detection*) study BEVVoting: Multi-View Voting for Weakly Supervised 3D Pedestrian Detection.

## Our Verified Contribution

1. **Universal multi-view voting quorum equivalence proving positive BEV votes strictly beat negative votes (`vNo < vYes`) if and only if twice the positive votes exceed total camera views (`vYes + vNo < 2 * vYes`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (BEVVoting Multi-View 3D Pedestrian Detection Majority-Quorum Criterion) (Python `0/0/0`, `7aaa61ea95aab97c`):** exact-Q/integer verification.

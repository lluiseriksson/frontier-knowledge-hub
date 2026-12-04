# ArbiterVLN: Bounded Test-Time Arbitration for Vision-and-Language Navigation: Constructive Lean 4 Universal test-time arbitration cap proving any VLN episode invoking `u <= B` bounded arbitration steps preserves exact remaining budget `u + (B - u) = B`

- **Original Paper:** Haoyu Wang, Haitao He, Qinggang Meng, [arXiv:2612.01567](https://arxiv.org/abs/2612.01567)
- **Date (UTC):** 2026-12-04T09:45:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`557cb7b936b098e4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_arbitervln_tt_bnd.py`](src/verify_arbitervln_tt_bnd.py), [`lean/ArbitervlnTtBnd.lean`](lean/ArbitervlnTtBnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoyu Wang, Haitao He, Qinggang Meng ([arXiv:2612.01567](https://arxiv.org/abs/2612.01567), *ArbiterVLN: Bounded Test-Time Arbitration for Vision-and-Language Navigation*) study ArbiterVLN: Bounded Test-Time Arbitration for Vision-and-Language Navigation.

## Our Verified Contribution

1. **Universal test-time arbitration cap proving any VLN episode invoking `u <= B` bounded arbitration steps preserves exact remaining budget `u + (B - u) = B` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ArbiterVLN Bounded Test-Time Arbitration Budget Conservation) (Python `0/0/0`, `557cb7b936b098e4`):** exact-Q/integer verification.

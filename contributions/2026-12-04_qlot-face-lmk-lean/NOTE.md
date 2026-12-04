# QLOT: Queried Learned Optimization for Face Landmark Tracking: Constructive Lean 4 Universal Two-Iteration Landmark-Tracking Contraction proving consecutive residual halvings `2 * e1 <= e0` and `2 * e2 <= e1` enforce `4 * e2 <= e0`

- **Original Paper:** Dominik Gschwind, Martin Weisenhorn, Hannes Badertscher, [arXiv:2612.04692](https://arxiv.org/abs/2612.04692)
- **Date (UTC):** 2026-12-04T18:58:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1c0e9abdef17d546`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qlot_face_lmk.py`](src/verify_qlot_face_lmk.py), [`lean/QlotFaceLmk.lean`](lean/QlotFaceLmk.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dominik Gschwind, Martin Weisenhorn, Hannes Badertscher ([arXiv:2612.04692](https://arxiv.org/abs/2612.04692), *QLOT: Queried Learned Optimization for Face Landmark Tracking*) study QLOT: Queried Learned Optimization for Face Landmark Tracking.

## Our Verified Contribution

1. **Universal Two-Iteration Landmark-Tracking Contraction proving consecutive residual halvings `2 * e1 <= e0` and `2 * e2 <= e1` enforce `4 * e2 <= e0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (QLOT Queried Learned Optimization Landmark-Error Contraction) (Python `0/0/0`, `1c0e9abdef17d546`):** exact-Q/integer verification.

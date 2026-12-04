# FaB-Fly: Foresight and Backtracking for Aerial Vision-and-Language Navigation: Constructive Lean 4 Universal aerial-backtracking bound proving taking `b <= f` corrective backtrack hops during `f` forward waypoints preserves exact net-displacement conservation (`(f - b) + b = f` and `f - b <= f + b`)

- **Original Paper:** Masanari Oi, Taiki Miyanishi, Nakamasa Inoue, Daisuke Oba, Naoaki Okazaki, [arXiv:2612.01211](https://arxiv.org/abs/2612.01211)
- **Date (UTC):** 2026-12-04T09:45:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`65131b4f9496e897`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fabfly_aerial_bt.py`](src/verify_fabfly_aerial_bt.py), [`lean/FabflyAerialBt.lean`](lean/FabflyAerialBt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Masanari Oi, Taiki Miyanishi, Nakamasa Inoue, Daisuke Oba, Naoaki Okazaki ([arXiv:2612.01211](https://arxiv.org/abs/2612.01211), *FaB-Fly: Foresight and Backtracking for Aerial Vision-and-Language Navigation*) study FaB-Fly: Foresight and Backtracking for Aerial Vision-and-Language Navigation.

## Our Verified Contribution

1. **Universal aerial-backtracking bound proving taking `b <= f` corrective backtrack hops during `f` forward waypoints preserves exact net-displacement conservation (`(f - b) + b = f` and `f - b <= f + b`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FaB-Fly Aerial-VLN Foresight-Backtracking Net-Progress Bound) (Python `0/0/0`, `65131b4f9496e897`):** exact-Q/integer verification.

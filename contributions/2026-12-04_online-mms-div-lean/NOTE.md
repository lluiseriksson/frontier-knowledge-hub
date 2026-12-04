# Online Fair Division with Maximin Share Information: Constructive Lean 4 Universal 3-Agent MMS Pigeonhole Bound proving that for any 3-bundle partition `(b1, b2, b3)` of total goods value `V = b1 + b2 + b3`, the minimum bundle `m = min (min b1 b2) b3` satisfies `3 * m <= V`

- **Original Paper:** Tianqi Chen, Huminhao Zhu, [arXiv:2612.05266](https://arxiv.org/abs/2612.05266)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`11ea17bd0e93de52`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_online_mms_div.py`](src/verify_online_mms_div.py), [`lean/OnlineMmsDiv.lean`](lean/OnlineMmsDiv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tianqi Chen, Huminhao Zhu ([arXiv:2612.05266](https://arxiv.org/abs/2612.05266), *Online Fair Division with Maximin Share Information*) study Online Fair Division with Maximin Share Information.

## Our Verified Contribution

1. **Universal 3-Agent MMS Pigeonhole Bound proving that for any 3-bundle partition `(b1, b2, b3)` of total goods value `V = b1 + b2 + b3`, the minimum bundle `m = min (min b1 b2) b3` satisfies `3 * m <= V` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Online Fair Division Maximin-Share (MMS) Pigeonhole Upper Bound) (Python `0/0/0`, `11ea17bd0e93de52`):** exact-Q/integer verification.

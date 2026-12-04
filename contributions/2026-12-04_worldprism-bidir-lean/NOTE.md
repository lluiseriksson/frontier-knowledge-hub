# WorldPrism: 3D Consistency for Video World Models via Bidirectional Cross-Space Verification: Constructive Lean 4 Universal Bidirectional Cycle-Consistency Bound proving that bounding combined forward-projection plus backward-lifting error `eFwd + eBwd <= eps` simultaneously certifies both directional residuals `eFwd <= eps ∧ eBwd <= eps`

- **Original Paper:** Hengyu Liu, Jiahao Lu, Ruijie Zhu, Sixiao Zheng, Yuan Liu, Wenbo Hu, Ying Shan, [arXiv:2612.04777](https://arxiv.org/abs/2612.04777)
- **Date (UTC):** 2026-12-04T18:59:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`46a1636716a9ec0e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_worldprism_bidir.py`](src/verify_worldprism_bidir.py), [`lean/WorldprismBidir.lean`](lean/WorldprismBidir.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hengyu Liu, Jiahao Lu, Ruijie Zhu, Sixiao Zheng, Yuan Liu, Wenbo Hu, Ying Shan ([arXiv:2612.04777](https://arxiv.org/abs/2612.04777), *WorldPrism: 3D Consistency for Video World Models via Bidirectional Cross-Space Verification*) study WorldPrism: 3D Consistency for Video World Models via Bidirectional Cross-Space Verification.

## Our Verified Contribution

1. **Universal Bidirectional Cycle-Consistency Bound proving that bounding combined forward-projection plus backward-lifting error `eFwd + eBwd <= eps` simultaneously certifies both directional residuals `eFwd <= eps ∧ eBwd <= eps` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (WorldPrism Bidirectional Cross-Space 3D-Consistency Verification Bound) (Python `0/0/0`, `46a1636716a9ec0e`):** exact-Q/integer verification.

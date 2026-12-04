# ArticuLatent: Grounding Articulation in Generative Latent Space: Constructive Lean 4 Universal Joint-Limit Clamping Soundness proving projecting any decoded articulation parameter `q` onto feasible joint range `[qLo, qHi]` (`qLo <= qHi`) via `Int.min qHi (Int.max qLo q)` satisfies `qLo <= proj ∧ proj <= qHi`

- **Original Paper:** Jiayi Liu, Bowen Wen, Zixi Liu, Yan Chang, Soha Pouya, Stan Birchfield, Tianwei Shen, Hesam Rabeti, [arXiv:2612.04937](https://arxiv.org/abs/2612.04937)
- **Date (UTC):** 2026-12-04T18:59:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0ee7fde1255f0b43`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_articulatent_gen.py`](src/verify_articulatent_gen.py), [`lean/ArticulatentGen.lean`](lean/ArticulatentGen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiayi Liu, Bowen Wen, Zixi Liu, Yan Chang, Soha Pouya, Stan Birchfield, Tianwei Shen, Hesam Rabeti ([arXiv:2612.04937](https://arxiv.org/abs/2612.04937), *ArticuLatent: Grounding Articulation in Generative Latent Space*) study ArticuLatent: Grounding Articulation in Generative Latent Space.

## Our Verified Contribution

1. **Universal Joint-Limit Clamping Soundness proving projecting any decoded articulation parameter `q` onto feasible joint range `[qLo, qHi]` (`qLo <= qHi`) via `Int.min qHi (Int.max qLo q)` satisfies `qLo <= proj ∧ proj <= qHi` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ArticuLatent Articulated-Joint Feasibility Interval Clamping Bound) (Python `0/0/0`, `0ee7fde1255f0b43`):** exact-Q/integer verification.

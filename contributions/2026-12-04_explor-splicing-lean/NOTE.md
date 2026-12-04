# Exploration through Splicing: Constructive Lean 4 Universal Spliced-Trajectory Horizon Bound proving splicing a positive prefix `1 <= p` with a positive suffix `1 <= s` within episode horizon `p + s <= H` strictly extends reach beyond either segment (`max p s < p + s`) while preserving slack `(p + s) + (H - (p + s)) = H`

- **Original Paper:** Itay Hazan, Lior Wolf, [arXiv:2612.06076](https://arxiv.org/abs/2612.06076)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`24f121a19b09e484`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_explor_splicing.py`](src/verify_explor_splicing.py), [`lean/ExplorSplicing.lean`](lean/ExplorSplicing.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Itay Hazan, Lior Wolf ([arXiv:2612.06076](https://arxiv.org/abs/2612.06076), *Exploration through Splicing*) study Exploration through Splicing.

## Our Verified Contribution

1. **Universal Spliced-Trajectory Horizon Bound proving splicing a positive prefix `1 <= p` with a positive suffix `1 <= s` within episode horizon `p + s <= H` strictly extends reach beyond either segment (`max p s < p + s`) while preserving slack `(p + s) + (H - (p + s)) = H` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Exploration-through-Splicing Prefix-Suffix Trajectory Horizon Conservation) (Python `0/0/0`, `24f121a19b09e484`):** exact-Q/integer verification.

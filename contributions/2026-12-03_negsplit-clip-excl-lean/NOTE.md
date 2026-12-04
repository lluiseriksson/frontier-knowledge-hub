# NegSplit: Learning to Match and Exclude for Negation-Aware Image-Text Matching: Constructive Lean 4 Universal negation-exclusion equivalence proving subtracting excluded-object similarity `s_ex` strictly penalizes an image (`s_pos - s_ex < s_pos`) IFF the forbidden object has positive presence (`0 < s_ex`)

- **Original Paper:** Kacper Bujak, Kamil Pi\k{e}tak, Dominik \.Zurek, Kamil Faber, [arXiv:2612.03892](https://arxiv.org/abs/2612.03892)
- **Date (UTC):** 2026-12-04T04:50:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ecd2e4500638cf68`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_negsplit_clip_excl.py`](src/verify_negsplit_clip_excl.py), [`lean/NegsplitClipExcl.lean`](lean/NegsplitClipExcl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kacper Bujak, Kamil Pi\k{e}tak, Dominik \.Zurek, Kamil Faber ([arXiv:2612.03892](https://arxiv.org/abs/2612.03892), *NegSplit: Learning to Match and Exclude for Negation-Aware Image-Text Matching*) study NegSplit: Learning to Match and Exclude for Negation-Aware Image-Text Matching.

## Our Verified Contribution

1. **Universal negation-exclusion equivalence proving subtracting excluded-object similarity `s_ex` strictly penalizes an image (`s_pos - s_ex < s_pos`) IFF the forbidden object has positive presence (`0 < s_ex`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NegSplit Negation-Aware Image-Text Matching Exclusion-Penalty Criterion) (Python `0/0/0`, `ecd2e4500638cf68`):** exact-Q/integer verification.

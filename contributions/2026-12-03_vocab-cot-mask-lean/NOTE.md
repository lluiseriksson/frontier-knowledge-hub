# Chain-of-Thought Breaks at Small Output Vocabularies While Direct Answers Survive: Constructive Lean 4 Universal logit-mask pruning theorem (`Vsub1 < Vsub2 < Vfull`)

- **Original Paper:** Tairan Fu, Carlos Arriaga, Javier Conde, Thomas Hikaru Clark, Pedro Reviriego, [arXiv:2612.03969](https://arxiv.org/abs/2612.03969)
- **Date (UTC):** 2026-12-04T02:33:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d8967b4e4fbddaf1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vocab_cot_mask.py`](src/verify_vocab_cot_mask.py), [`lean/VocabCotMask.lean`](lean/VocabCotMask.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tairan Fu, Carlos Arriaga, Javier Conde, Thomas Hikaru Clark, Pedro Reviriego ([arXiv:2612.03969](https://arxiv.org/abs/2612.03969), *Chain-of-Thought Breaks at Small Output Vocabularies While Direct Answers Survive*) study Chain-of-Thought Breaks at Small Output Vocabularies While Direct Answers Survive.

## Our Verified Contribution

1. **Universal logit-mask pruning theorem (`Vsub1 < Vsub2 < Vfull`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Output-Vocabulary Pruning for Chain-of-Thought: Masked-Token Exclusion Law) (Python `0/0/0`, `d8967b4e4fbddaf1`):** exact-Q/integer verification.

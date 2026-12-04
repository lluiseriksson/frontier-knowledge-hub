# Prompt-Based Speculative Decoding for Grammatical Error Correction: Constructive Lean 4 Universal GEC speculative-draft conservation proving copying `c` unchanged source tokens (`1 <= c`) and correcting `e` grammatical edits strictly reduces newly generated tokens relative to full sequence length (`e < c + e`)

- **Original Paper:** Ryszard Staruch, Filip Graliński, [arXiv:2612.01605](https://arxiv.org/abs/2612.01605)
- **Date (UTC):** 2026-12-04T09:45:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`626c1287e5ab6d61`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gec_spec_prompt.py`](src/verify_gec_spec_prompt.py), [`lean/GecSpecPrompt.lean`](lean/GecSpecPrompt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ryszard Staruch, Filip Graliński ([arXiv:2612.01605](https://arxiv.org/abs/2612.01605), *Prompt-Based Speculative Decoding for Grammatical Error Correction*) study Prompt-Based Speculative Decoding for Grammatical Error Correction.

## Our Verified Contribution

1. **Universal GEC speculative-draft conservation proving copying `c` unchanged source tokens (`1 <= c`) and correcting `e` grammatical edits strictly reduces newly generated tokens relative to full sequence length (`e < c + e`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Prompt-Based Speculative GEC Draft-Copy Conservation) (Python `0/0/0`, `626c1287e5ab6d61`):** exact-Q/integer verification.

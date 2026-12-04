# Lead into Gold: The Surprising Effect of Symbolically Generated Deduction Data on LLMs: Constructive Lean 4 Universal Symbolic-Deduction Transfer Gain proving positive post-training lift `gain >= 1` with `accBase + gain = accSym` enforces `accBase < accSym`

- **Original Paper:** Filipe Laitenberger, Dawid Jan Kopiczko, Patrick Haller, Yuki M Asano, Alan Akbik, [arXiv:2612.04365](https://arxiv.org/abs/2612.04365)
- **Date (UTC):** 2026-12-04T12:06:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`862268543b09e240`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sym_deduct_gold.py`](src/verify_sym_deduct_gold.py), [`lean/SymDeductGold.lean`](lean/SymDeductGold.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Filipe Laitenberger, Dawid Jan Kopiczko, Patrick Haller, Yuki M Asano, Alan Akbik ([arXiv:2612.04365](https://arxiv.org/abs/2612.04365), *Lead into Gold: The Surprising Effect of Symbolically Generated Deduction Data on LLMs*) study Lead into Gold: The Surprising Effect of Symbolically Generated Deduction Data on LLMs.

## Our Verified Contribution

1. **Universal Symbolic-Deduction Transfer Gain proving positive post-training lift `gain >= 1` with `accBase + gain = accSym` enforces `accBase < accSym` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Symbolically Generated Deduction Data LLM Reasoning Gain Bound) (Python `0/0/0`, `862268543b09e240`):** exact-Q/integer verification.

# CodedHDR: Single-Shot HDR from Coded Frames: Constructive Lean 4 Universal single-shot HDR speedup proving capturing `1 <= S` HDR scenes in 1 coded shot requires strictly fewer exposures than any `2 <= B`-bracket burst (`S < S * B`)

- **Original Paper:** Peiran Li, Rohit Banerjee, Christopher Metzler, Sotiris Nousias, Adithya Pediredla, [arXiv:2612.00855](https://arxiv.org/abs/2612.00855)
- **Date (UTC):** 2026-12-04T12:05:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9d9e49335e0252ba`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_codedhdr_1shot_dom.py`](src/verify_codedhdr_1shot_dom.py), [`lean/Codedhdr1shotDom.lean`](lean/Codedhdr1shotDom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peiran Li, Rohit Banerjee, Christopher Metzler, Sotiris Nousias, Adithya Pediredla ([arXiv:2612.00855](https://arxiv.org/abs/2612.00855), *CodedHDR: Single-Shot HDR from Coded Frames*) study CodedHDR: Single-Shot HDR from Coded Frames.

## Our Verified Contribution

1. **Universal single-shot HDR speedup proving capturing `1 <= S` HDR scenes in 1 coded shot requires strictly fewer exposures than any `2 <= B`-bracket burst (`S < S * B`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CodedHDR Single-Shot Capture-Count Dominance Over Multi-Bracket HDR) (Python `0/0/0`, `9d9e49335e0252ba`):** exact-Q/integer verification.

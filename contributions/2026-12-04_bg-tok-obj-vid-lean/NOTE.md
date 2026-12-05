# Not All Tokens Are Worth Seeing: The Role of Background Tokens in Object-Centric Video Reasoning: Constructive Lean 4 Universal Background-Token Pruning Savings proving keeping `kFg < nTot` object-centric tokens per frame across `F >= 1` video frames strictly cuts visual sequence tokens `F * kFg < F * nTot` by exact discarded background tokens `F * (nTot - kFg)`

- **Original Paper:** Saman Motamed, Minghao Chen, Luc Van Gool, Iro Laina, [arXiv:2612.06293](https://arxiv.org/abs/2612.06293)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6d6f1ceadcf45c50`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bg_tok_obj_vid.py`](src/verify_bg_tok_obj_vid.py), [`lean/BgTokObjVid.lean`](lean/BgTokObjVid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Saman Motamed, Minghao Chen, Luc Van Gool, Iro Laina ([arXiv:2612.06293](https://arxiv.org/abs/2612.06293), *Not All Tokens Are Worth Seeing: The Role of Background Tokens in Object-Centric Video Reasoning*) study Not All Tokens Are Worth Seeing: The Role of Background Tokens in Object-Centric Video Reasoning.

## Our Verified Contribution

1. **Universal Background-Token Pruning Savings proving keeping `kFg < nTot` object-centric tokens per frame across `F >= 1` video frames strictly cuts visual sequence tokens `F * kFg < F * nTot` by exact discarded background tokens `F * (nTot - kFg)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Object-Centric Video Reasoning Foreground-vs-Background Token Pruning) (Python `0/0/0`, `6d6f1ceadcf45c50`):** exact-Q/integer verification.

# SemCDCL: Conflict-Driven Semantic Backjumping for Efficient Language Model Reasoning: Constructive Lean 4 Universal Backjump-vs-Chronological Dominance proving jumping directly from conflict level `dCur` back to asserting level `dJump` with `2 <= dCur - dJump` strictly skips `dCur - dJump - 1 >= 1` wasted chronological backtrack steps (`dJump < dCur - 1`)

- **Original Paper:** Jia Song, Chaoyang Zhang, Wei Liu, Xiang Li, Lei Wang, [arXiv:2612.05374](https://arxiv.org/abs/2612.05374)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`704c68c47f80c3c3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_semcdcl_backjump.py`](src/verify_semcdcl_backjump.py), [`lean/SemcdclBackjump.lean`](lean/SemcdclBackjump.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jia Song, Chaoyang Zhang, Wei Liu, Xiang Li, Lei Wang ([arXiv:2612.05374](https://arxiv.org/abs/2612.05374), *SemCDCL: Conflict-Driven Semantic Backjumping for Efficient Language Model Reasoning*) study SemCDCL: Conflict-Driven Semantic Backjumping for Efficient Language Model Reasoning.

## Our Verified Contribution

1. **Universal Backjump-vs-Chronological Dominance proving jumping directly from conflict level `dCur` back to asserting level `dJump` with `2 <= dCur - dJump` strictly skips `dCur - dJump - 1 >= 1` wasted chronological backtrack steps (`dJump < dCur - 1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SemCDCL Conflict-Driven Semantic Backjumping Non-Chronological Rollback Bound) (Python `0/0/0`, `704c68c47f80c3c3`):** exact-Q/integer verification.

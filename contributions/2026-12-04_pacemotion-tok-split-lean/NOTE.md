# Pace Motion Your Way: Decoupling Content and Timing in Motion Tokenization: Constructive Lean 4 Universal motion-token decoupling proving varying timing tokens (`t1 < t2`) while holding content tokens `c` fixed strictly changes total motion sequence length by the exact timing delta (`c + t1 < c + t2` and `(c + t2) - (c + t1) = t2 - t1`)

- **Original Paper:** Yoonhyeok Choi, Youngmin Kim, Donghyun Kim, Junhyeok Kim, Seong Jae Hwang, [arXiv:2612.01596](https://arxiv.org/abs/2612.01596)
- **Date (UTC):** 2026-12-04T09:45:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f1695f6f41df640f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pacemotion_tok_split.py`](src/verify_pacemotion_tok_split.py), [`lean/PacemotionTokSplit.lean`](lean/PacemotionTokSplit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yoonhyeok Choi, Youngmin Kim, Donghyun Kim, Junhyeok Kim, Seong Jae Hwang ([arXiv:2612.01596](https://arxiv.org/abs/2612.01596), *Pace Motion Your Way: Decoupling Content and Timing in Motion Tokenization*) study Pace Motion Your Way: Decoupling Content and Timing in Motion Tokenization.

## Our Verified Contribution

1. **Universal motion-token decoupling proving varying timing tokens (`t1 < t2`) while holding content tokens `c` fixed strictly changes total motion sequence length by the exact timing delta (`c + t1 < c + t2` and `(c + t2) - (c + t1) = t2 - t1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Pace-Motion Decoupled Content-Timing Token Conservation) (Python `0/0/0`, `f1695f6f41df640f`):** exact-Q/integer verification.

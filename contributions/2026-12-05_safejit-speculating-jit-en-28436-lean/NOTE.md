# SafeJIT: A Speculating JIT Engine Verified Down to the Machine Code: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Gabriel Ebner, [arXiv:2611.28436](https://arxiv.org/abs/2611.28436)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5efbb5353df7d51d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_safejit_speculating_jit_en_28436.py`](src/verify_safejit_speculating_jit_en_28436.py), [`lean/SafejitSpeculatingJitEn28436.lean`](lean/SafejitSpeculatingJitEn28436.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gabriel Ebner ([arXiv:2611.28436](https://arxiv.org/abs/2611.28436), *SafeJIT: A Speculating JIT Engine Verified Down to the Machine Code*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `5efbb5353df7d51d`):** exact rational/integer verification.

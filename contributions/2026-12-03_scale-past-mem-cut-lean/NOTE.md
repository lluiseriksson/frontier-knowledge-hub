# Scaling Past Memorization: Constructive Lean 4 Universal cutoff-isolation equivalence proving a benchmark of `pre + post` items is 100% look-ahead-bias-free (`post = pre + post`) IFF zero pre-cutoff items remain (`pre = 0`)

- **Original Paper:** Bradford Levy, Humzah Merchant, [arXiv:2612.03106](https://arxiv.org/abs/2612.03106)
- **Date (UTC):** 2026-12-04T02:34:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`da052d055fc6ee9a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_scale_past_mem_cut.py`](src/verify_scale_past_mem_cut.py), [`lean/ScalePastMemCut.lean`](lean/ScalePastMemCut.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bradford Levy, Humzah Merchant ([arXiv:2612.03106](https://arxiv.org/abs/2612.03106), *Scaling Past Memorization*) study Scaling Past Memorization.

## Our Verified Contribution

1. **Universal cutoff-isolation equivalence proving a benchmark of `pre + post` items is 100% look-ahead-bias-free (`post = pre + post`) IFF zero pre-cutoff items remain (`pre = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Scaling Past Memorization Pre-Cutoff vs Post-Cutoff Contamination Split) (Python `0/0/0`, `da052d055fc6ee9a`):** exact-Q/integer verification.

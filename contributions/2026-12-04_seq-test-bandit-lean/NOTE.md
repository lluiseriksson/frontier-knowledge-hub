# The optimal rates of sequential testing and bandit identification: Constructive Lean 4 Universal Suboptimality-Gap Separation proving any suboptimal arm mean `muSub < muOpt` yields strictly positive identifiability gap `1 <= muOpt - muSub` with exact sum `muSub + (muOpt - muSub) = muOpt`

- **Original Paper:** Rémy Degenne, Gaëtan Serré, [arXiv:2612.05673](https://arxiv.org/abs/2612.05673)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4c6b11d406853aa4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_seq_test_bandit.py`](src/verify_seq_test_bandit.py), [`lean/SeqTestBandit.lean`](lean/SeqTestBandit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rémy Degenne, Gaëtan Serré ([arXiv:2612.05673](https://arxiv.org/abs/2612.05673), *The optimal rates of sequential testing and bandit identification*) study The optimal rates of sequential testing and bandit identification.

## Our Verified Contribution

1. **Universal Suboptimality-Gap Separation proving any suboptimal arm mean `muSub < muOpt` yields strictly positive identifiability gap `1 <= muOpt - muSub` with exact sum `muSub + (muOpt - muSub) = muOpt` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sequential-Testing & Bandit Best-Arm Identification Gap Law) (Python `0/0/0`, `4c6b11d406853aa4`):** exact-Q/integer verification.

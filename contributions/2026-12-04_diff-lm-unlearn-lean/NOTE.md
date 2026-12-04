# Looking Back to Forget: Self-Anchored Unlearning Along the Generation Trajectory of Diffusion Language Models: Constructive Lean 4 Universal unlearning-set partition proving partitioning corpus concepts into retained (`nRet`) and targeted-forget (`nFgt`) disjoint subsets (`nRet + nFgt = nTot`) bounds retained mass (`nRet <= nTot`) and fixes `nFgt = nTot - nRet`

- **Original Paper:** Ruihao Pan, Suhang Wang, [arXiv:2612.02055](https://arxiv.org/abs/2612.02055)
- **Date (UTC):** 2026-12-04T09:44:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d9bb228d9e74898b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diff_lm_unlearn.py`](src/verify_diff_lm_unlearn.py), [`lean/DiffLmUnlearn.lean`](lean/DiffLmUnlearn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruihao Pan, Suhang Wang ([arXiv:2612.02055](https://arxiv.org/abs/2612.02055), *Looking Back to Forget: Self-Anchored Unlearning Along the Generation Trajectory of Diffusion Language Models*) study Looking Back to Forget: Self-Anchored Unlearning Along the Generation Trajectory of Diffusion Language Models.

## Our Verified Contribution

1. **Universal unlearning-set partition proving partitioning corpus concepts into retained (`nRet`) and targeted-forget (`nFgt`) disjoint subsets (`nRet + nFgt = nTot`) bounds retained mass (`nRet <= nTot`) and fixes `nFgt = nTot - nRet` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Diffusion-LM Self-Anchored Unlearning Retain-vs-Forget Partition Law) (Python `0/0/0`, `d9bb228d9e74898b`):** exact-Q/integer verification.
